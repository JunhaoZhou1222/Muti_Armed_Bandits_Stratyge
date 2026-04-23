import random
import math

def UCB_stratyge(T, prob):
    K = len(prob)
    total_reward = 0

    n = [0] * K
    avg_reward = [0.0] * K

    for i in range(K):
        if random.random() < prob[i]:
            reward = 1
        else:
            reward = 0

        n[i] = 1 #第一次
        avg_reward[i] = float(reward)
        total_reward += reward
    print("完成初始")

    for t in range(K, T):
        ucb_score = [0.0] * K

        for i in range(K):
            exploration = math.sqrt((2*math.log(t)) / n[i])
            
            ucb_score[i] =  avg_reward[i] + exploration

        best_jar = ucb_score.index(max(ucb_score))

        if random.random() < prob[best_jar]:
            reward = 1
        else:
            reward = 0

        total_reward += reward

        n[best_jar] += 1
        avg_reward[best_jar] = avg_reward[best_jar] + (reward - avg_reward[best_jar]) / n[best_jar]
    return total_reward, n, avg_reward

if __name__ == "__main__":
    T = 1000
    prob = [0.8, 0.5, 0.2]
    perfect_score = T * max(prob)
    total_reward, n, avg_reward = UCB_stratyge(T, prob)
    regret = perfect_score - total_reward
    print(perfect_score)
    print(total_reward)
    print(regret)
