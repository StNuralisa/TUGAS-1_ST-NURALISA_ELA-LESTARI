items = [
    ("P1", "Tenda Ringan", 6, 40),
    ("P2", "Kompor Portable", 3, 25),
    ("P3", "Sleeping Bag", 4, 30),
    ("P4", "Jaket Gunung", 2, 18),
    ("P5", "Matras Lipat", 3, 20),
    ("P6", "Senter Kepala", 1, 10),
    ("P7", "GPS Tracker", 2, 22),
    ("P8", "Alat Masak Set", 5, 32),
    ("P9", "Kotak P3K", 2, 16),
    ("P10", "Power Bank Besar", 4, 28),
]

capacity = 15
n = len(items)

weights = [item[2] for item in items]
values = [item[3] for item in items]

dp = [[0] * (capacity + 1) for _ in range(n + 1)]

for i in range(1, n + 1):
    for w in range(capacity + 1):
        if weights[i - 1] <= w:
            dp[i][w] = max(
                dp[i - 1][w],
                dp[i - 1][w - weights[i - 1]] + values[i - 1]
            )
        else:
            dp[i][w] = dp[i - 1][w]

w = capacity
selected_items = []

for i in range(n, 0, -1):
    if dp[i][w] != dp[i - 1][w]:
        selected_items.append(items[i - 1][0])
        w -= weights[i - 1]

selected_items.reverse()

# Output
print("Nilai Maksimum:", dp[n][capacity])
print("Item Terpilih:", selected_items)
print("Total Berat:", sum(weights[int(item[1:]) - 1] for item in selected_items))
