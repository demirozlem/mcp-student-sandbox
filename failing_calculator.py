def average_ratios(numbers):
    total = 0
    valid_count = 0
    for i in range(len(numbers)):
        # Sıfıra bölme hatasından kaçınmak için, sıfır değerlerini atlıyoruz
        if numbers[i] != 0:
            total += 100 / numbers[i]
            valid_count += 1
    return total / valid_count if valid_count > 0 else 0

print(average_ratios([10, 5, 0]))