import random

def epsilon_greedy(T, prob, epsilon):
    K = len(prob)
    time_step = 0
    total_reward = 0

    n = [0] * K
    avg_reward = [0.0] * K

    for t in range(T):
        if random.random() < epsilon:
            jar = random.choice(range(K))
        else:
            jar = avg_reward.index(max(avg_reward))

        if random.random() < prob[jar]:
            reward = 1
        else:
            reward = 0

        total_reward += reward
        
        n[jar] += 1
        avg_reward[jar] = avg_reward[jar] + (reward - avg_reward[jar])/ n[jar]
    
    return total_reward, avg_reward, n

if __name__ == "__main__":
    T = 1000
    prob = [0.8,0.5,0.2]
    epsilon = 0.2
    total_reward, avg_reward, n = epsilon_greedy(T, prob, epsilon)
    print(total_reward)
    print(avg_reward)
    print(n)



