import random

def random_explore(T, prob):
    total_reward = 0
    jars = [0,1,2]
    for time_steps in range(T):
        jar = random.choice(jars)

        if random.random() < prob[jar]:
            reward = 1
        else:
            reward = 0

        total_reward += reward
    return total_reward

if __name__ == "__main__":
     T = 1000
     prob = [0.8,0.5,0.2]
     print(random_explore(T, prob))
