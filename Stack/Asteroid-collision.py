class Solution:
    def asteroidCollision(self, asteroids: list[int]) -> list[int]:
        state = []

        for num in asteroids:
            while state and num < 0 and state[-1] > 0:
                if state[-1] < abs(num):
                    state.pop()
                    continue

                elif state[-1] == abs(num):
                    state.pop()
                    break

                else:
                    break
            else:
                state.append(num)

        return state
