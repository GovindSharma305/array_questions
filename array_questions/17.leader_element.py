def find_leader_elements(arr):
    n = len(arr)
    leaders = []
    max_from_right = arr[n - 1]
    leaders.append(max_from_right)

    for i in range(n - 2, -1, -1):
        if arr[i] > max_from_right:
            max_from_right = arr[i]
            leaders.append(max_from_right)

    return leaders[::-1]  # Reverse to maintain original order

# Example usage
if __name__ == "__main__":
    array = [16, 17, 4, 3, 5, 2]
    print("Leader elements are:", find_leader_elements(array))