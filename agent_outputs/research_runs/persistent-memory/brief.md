# Discover novel approaches to improving persistent memory in LLM agents. Focus on learning which information to retain or forget based on downstream usefulness. Explore reinforcement learning, cognitive science, and database systems. Prioritize methods that do not require retraining the base LLM.

## Findings

More recent work (Oh et al., 2016) has went beyond these architectures by using memory networks which can allow more sophisticated addressing schemes over the past k frames. [W2594903727](https://openalex.org/W2594903727)

Learning Exploration Policies for Navigation shows that learned exploration policies can explore better than classical approaches based on geometry alone and generic learning-based exploration techniques. [W2914608873](https://openalex.org/W2914608873)

Learning to Navigate in Complex Environments formulates the navigation question as a reinforcement learning problem and shows that data efficiency and task performance can be dramatically improved by relying on additional auxiliary tasks leveraging multimodal sensory inputs. [W2567015638](https://openalex.org/W2567015638)

Deep Recurrent Q-Learning for Partially Observable MDPs presents a controller that integrates information through time and replicates DQN's performance on standard Atari games and partially observed equivalents featuring flickering game screens. [W2121092017](https://openalex.org/W2121092017)

We present an extension of DQN by "soft" and "hard" attention mechanisms. [W2195446438](https://openalex.org/W2195446438)

## Research directions

Reinforcement learning techniques, such as Deep Recurrent Q-Learning, can be adapted to improve persistent memory in LLM agents by integrating information through time. [W2121092017](https://openalex.org/W2121092017)

Attention mechanisms, as presented in Deep Attention Recurrent Q-Network, can be applied to improve persistent memory in LLM agents by allowing the model to focus on relevant information. [W2195446438](https://openalex.org/W2195446438)

## Open questions

- The evidence provided focuses on reinforcement learning and navigation tasks, but does not explicitly address learning which information to retain or forget based on downstream usefulness.

## Source excerpts

**1. [Neural Map: Structured Memory for Deep Reinforcement Learning](https://openalex.org/W2594903727)**

> More recent work (Oh et al., 2016) has went beyond these architectures by using memory networks which can allow more sophisticated addressing schemes over the past k frames.

**2. [Neural Map: Structured Memory for Deep Reinforcement Learning](https://openalex.org/W2594903727)**

> We demonstrate empirically that the Neural Map surpasses previous DRL memories on a set of challenging 2D and 3D maze environments and show that it is capable of generalizing to environments that were not seen during training.

**3. [Learning Exploration Policies for Navigation](https://openalex.org/W2914608873)**

> But, how to effectively explore a new environment to enable a variety of down-stream tasks has received much less attention.

**4. [Learning Exploration Policies for Navigation](https://openalex.org/W2914608873)**

> We show that our learned exploration policies can explore better than classical approaches based on geometry alone and generic learning-based exploration techniques.

**5. [Learning to Navigate in Complex Environments](https://openalex.org/W2567015638)**

> In this work we formulate the navigation question as a reinforcement learning problem and show that data efficiency and task performance can be dramatically improved by relying on additional auxiliary tasks leveraging multimodal sensory inputs.

**6. [Deep Recurrent Q-Learning for Partially Observable MDPs](https://openalex.org/W2121092017)**

> However, these controllers have limited memory and rely on being able to perceive the complete game screen at each decision point.

**7. [Deep Recurrent Q-Learning for Partially Observable MDPs](https://openalex.org/W2121092017)**

> The resulting \textit{Deep Recurrent Q-Network} (DRQN), although capable of seeing only a single frame at each timestep, successfully integrates information through time and replicates DQN's performance on standard Atari games and partially observed equivalents featuring flickering game screens.

**8. [Deep Attention Recurrent Q-Network](https://openalex.org/W2195446438)**

> We present an extension of DQN by "soft" and "hard" attention mechanisms.
