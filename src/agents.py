import random
from collections import defaultdict
import numpy as np


class RandomAgent:
    #agent bazowy

    def __init__(self, actions=(0, 1, 2, 3), seed = 42):
        self.actions = list(actions)
        self.rng = random.Random(seed)

    def start_episode(self):
        pass

    def select_action(self, state, eval_mode = False) -> int:
        return self.rng.choice(self.actions)

    def update(self, state, action: int, reward: float, next_state, done: bool):
        pass

    def decay_epsilon(self):
        pass


class QLearningAgent:
    #tablicowy agent Q-learning oparty na slowniku   defaultdict

    def __init__(self, actions=(0, 1, 2, 3), alpha = 0.2, gamma = 0.99, epsilon_start = 1.0, epsilon_end = 0.05, epsilon_decay = 0.999, seed = 42):

        self.actions = list(actions)
        self.n_actions = len(self.actions)
        self.alpha = alpha
        self.gamma = gamma
        self.epsilon = epsilon_start
        self.epsilon_end = epsilon_end
        self.epsilon_decay = epsilon_decay
        self.rng = random.Random(seed)

        #słownik Q[stan] -> wektor wartości dla 4 akcji
        self.q_table = defaultdict(lambda: np.zeros(self.n_actions, dtype=np.float64))

    def start_episode(self):
        pass

    def select_action(self, state, eval_mode: bool = False) -> int:
        q_vals = self.q_table[state]
        max_q = float(np.max(q_vals))
        greedy_actions = [a for a in self.actions if np.isclose(q_vals[a], max_q)]

        if eval_mode or self.rng.random() > self.epsilon:
            return self.rng.choice(greedy_actions)
        return self.rng.choice(self.actions)

    def update(self, state, action: int, reward: float, next_state, done: bool):
        current_q = self.q_table[state][action]
        if done:
            delta = reward - current_q
        else:
            delta = reward + self.gamma * float(np.max(self.q_table[next_state])) - current_q
        self.q_table[state][action] += self.alpha * delta

    def decay_epsilon(self): #zmniejsza wspolczunnik eksploracji na koniec epizodu
        self.epsilon = max(self.epsilon_end, self.epsilon * self.epsilon_decay)


class QLambdaAgent(QLearningAgent):
    #tablicowy agent Q(lambda)

    def __init__(self, actions=(0, 1, 2, 3), alpha = 0.2, gamma = 0.99, lambd = 0.8, epsilon_start = 1.0, epsilon_end = 0.05, epsilon_decay = 0.999, seed = 42):
        
        super().__init__(actions=actions, alpha=alpha, gamma=gamma, epsilon_start=epsilon_start, epsilon_end=epsilon_end, epsilon_decay=epsilon_decay, seed=seed)
        self.lambd = lambd
        self.traces = defaultdict(float)
        self._last_was_greedy = True

    def start_episode(self):
        self.traces.clear()
        self._last_was_greedy = True

    def select_action(self, state, eval_mode = False) -> int:
        q_vals = self.q_table[state]
        max_q = float(np.max(q_vals))
        greedy_actions = [a for a in self.actions if np.isclose(q_vals[a], max_q)]

        if eval_mode or self.rng.random() > self.epsilon:
            action = self.rng.choice(greedy_actions)
            self._last_was_greedy = True
        else:
            action = self.rng.choice(self.actions)
            self._last_was_greedy = action in greedy_actions

        if not eval_mode and not self._last_was_greedy:
            self.traces.clear()

        return action

    def update(self, state, action: int, reward: float, next_state, done: bool):
        current_q = self.q_table[state][action]
        if done:
            delta = reward - current_q
        else:
            delta = reward + self.gamma * float(np.max(self.q_table[next_state])) - current_q

        self.traces[(state, action)] = 1.0

        to_delete = []
        for (s, a), trace_val in self.traces.items():
            self.q_table[s][a] += self.alpha * delta * trace_val
            new_trace = trace_val * self.gamma * self.lambd
            if done or new_trace < 1e-4:
                to_delete.append((s, a))
            else:
                self.traces[(s, a)] = new_trace

        for key in to_delete:
            del self.traces[key]