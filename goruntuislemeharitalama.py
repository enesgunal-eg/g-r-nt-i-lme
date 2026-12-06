height, width = map(int, input("Goruntu yuksekligi (satir) ve genisligi (sutun): ").split())

pixels = []
print("Piksel parlaklik degerlerini girin (0: siyah, 255: beyaz):")

total_brightness = 0
bright_pixels = 0

for r in range(height):
    row = list(map(int, input().split()))
    pixels.append(row)
    for c in range(width):
        total_brightness += pixels[r][c]
        if pixels[r][c] >= 128:
            bright_pixels += 1

brightest_row = 1
max_row_sum = -1
for r in range(height):
    row_sum = 0
    for c in range(width):
        row_sum += pixels[r][c]
    if row_sum > max_row_sum:
        max_row_sum = row_sum
        brightest_row = r + 1

brightest_col = 1
max_col_sum = -1
for c in range(width):
    col_sum = 0
    for r in range(height):
        col_sum += pixels[r][c]
    if col_sum > max_col_sum:
        max_col_sum = col_sum
        brightest_col = c + 1

avg_brightness = total_brightness / (height * width)

print(f"Ortalama parlaklik: {avg_brightness:.1f} / 255")
print(f"Parlak (nesne) piksel alani: {bright_pixels}")
print(f"En yogun satir (Y ekseni): {brightest_row}")
print(f"En yogun sutun (X ekseni): {brightest_col}")