import os
from bisect import bisect_right


def by_capacity(items, capacity):
    dp = [0] * (capacity + 1)
    for weight, value in items:
        for room in range(capacity, weight - 1, -1):
            candidate = dp[room - weight] + value
            if candidate > dp[room]:
                dp[room] = candidate
    return dp[capacity]


def by_value(items, total_value, capacity):
    infinity = sum(weight for weight, _ in items) + 1
    dp = [infinity] * (total_value + 1)
    dp[0] = 0
    reached = 0
    for weight, value in items:
        for score in range(reached + value, value - 1, -1):
            candidate = dp[score - value] + weight
            if candidate < dp[score]:
                dp[score] = candidate
        reached += value
    for score in range(total_value, -1, -1):
        if dp[score] <= capacity:
            return score
    return 0


def subsets(items, capacity):
    result = [(0, 0)]
    for weight, value in items:
        result += [(old_weight + weight, old_value + value)
                   for old_weight, old_value in result
                   if old_weight + weight <= capacity]
    return result


def meet_in_middle(items, capacity):
    middle = len(items) // 2
    left = subsets(items[:middle], capacity)
    left.sort()
    weights = []
    values = []
    best = -1
    for weight, value in left:
        if value > best:
            weights.append(weight)
            values.append(value)
            best = value
    answer = 0
    for weight, value in subsets(items[middle:], capacity):
        index = bisect_right(weights, capacity - weight) - 1
        if index >= 0:
            candidate = value + values[index]
            if candidate > answer:
                answer = candidate
    return answer


def solve(items, capacity):
    if not items:
        return 0
    if sum(weight for weight, _ in items) <= capacity:
        return sum(value for _, value in items)
    total_value = sum(value for _, value in items)
    if len(items) * capacity <= len(items) * total_value and len(items) * capacity <= 2_000_000:
        return by_capacity(items, capacity)
    if len(items) * total_value <= 2_000_000:
        return by_value(items, total_value, capacity)
    return meet_in_middle(items, capacity)


def main():
    input_dir = os.environ.get('MAKEFUN_INPUT_DIR', '/input')
    output_dir = os.environ.get('MAKEFUN_OUTPUT_DIR', '/output')
    name = os.listdir(input_dir)[0]
    numbers = list(map(int, open(input_dir + '/' + name, 'rb').read().split()))
    position = 1
    answers = []
    for _ in range(numbers[0]):
        count = numbers[position]
        capacity = numbers[position + 1]
        position += 2
        items = []
        for index in range(position, position + 2 * count, 2):
            weight = numbers[index]
            value = numbers[index + 1]
            if weight <= capacity and value:
                items.append((weight, value))
        position += 2 * count
        answers.append(str(solve(items, capacity)))
    os.makedirs(output_dir, exist_ok=True)
    with open(output_dir + '/' + name[:-3] + '.out', 'w') as output:
        output.write('\n'.join(answers) + '\n')


main()
