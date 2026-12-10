"""Variable-size categorical paper selector with a pooled state value."""

from dataclasses import dataclass
import torch
from torch import nn
from torch.distributions import Categorical


class Selector(nn.Module):
    def __init__(self):
        super().__init__()
        self.hidden = nn.Sequential(nn.Linear(776, 64), nn.Tanh())
        self.actor = nn.Linear(64, 1)
        self.critic = nn.Linear(64, 1)

    def forward(self, features):
        hidden = self.hidden(features)
        return Categorical(logits=self.actor(hidden).squeeze(-1)), self.critic(hidden.mean(0)).squeeze()


class PaperGraphSelector(Selector):
    """PPO actor/critic over full paper text embeddings, graph vectors and search context."""

    schema = "paper-text-graph-ppo-v1"

    def __init__(self, graph_dim):
        super().__init__()
        self.graph_dim = graph_dim
        # Text, query-by-text interaction, projected GraphSAGE vector, eight search features.
        self.hidden = nn.Sequential(nn.Linear(2 * 768 + graph_dim + 8, 64), nn.Tanh())

    def candidate_features(self, corpus, query, gap, shortlist, read, remaining):
        if corpus.graph is None or corpus.graph.shape[1] != self.graph_dim:
            raise ValueError("Paper/graph policy requires the matching graph embedding dimension")
        paper = corpus.x[shortlist.nodes]  # Frozen SciBERT(title + abstract).
        graph = corpus.graph[shortlist.nodes]
        context = corpus.features(query, gap, shortlist, read, remaining)[:, -8:]
        return torch.cat((paper, paper * corpus.encode(query), graph, context), dim=1)


@dataclass
class Decision:
    features: torch.Tensor
    action: int
    log_prob: float
    value: float
    reward: int


def ppo_update(model, optimizer, episodes, passes=4, batch_size=64):
    steps, advantages, targets = [], [], []
    for trajectory in episodes:
        next_value = running = 0.0
        adv = []
        for step in reversed(trajectory):
            delta = step.reward + next_value - step.value
            running = delta + 0.95 * running
            next_value = step.value
            adv.append(running)
        adv.reverse()
        steps.extend(trajectory)
        advantages.extend(adv)
        targets.extend(a + step.value for a, step in zip(adv, trajectory))
    if not steps:
        raise ValueError("No on-policy decisions were collected")
    advantage = torch.tensor(advantages)
    if len(steps) > 1:
        advantage = (advantage - advantage.mean()) / advantage.std(unbiased=False).clamp_min(1e-8)
    targets = torch.tensor(targets)
    old = torch.tensor([s.log_prob for s in steps])
    last_loss = 0.0
    for _ in range(passes):
        for idx in torch.randperm(len(steps)).split(batch_size):
            logs, entropies, values = [], [], []
            for j in idx.tolist():
                s = steps[j]
                dist, value = model(s.features)
                logs.append(dist.log_prob(torch.tensor(s.action)))
                entropies.append(dist.entropy())
                values.append(value)
            ratio = (torch.stack(logs) - old[idx]).exp()
            policy = torch.minimum(ratio * advantage[idx], ratio.clamp(0.8, 1.2) * advantage[idx])
            loss = (
                -policy.mean()
                + 0.5 * (torch.stack(values) - targets[idx]).square().mean()
                - 0.01 * torch.stack(entropies).mean()
            )
            optimizer.zero_grad()
            loss.backward()
            nn.utils.clip_grad_norm_(model.parameters(), 0.5)
            optimizer.step()
            last_loss = float(loss.detach())
    return {
        "decisions": len(steps),
        "last_minibatch_loss": last_loss,
        "mean_episode_reward": sum(sum(s.reward for s in ep) for ep in episodes) / len(episodes),
    }
