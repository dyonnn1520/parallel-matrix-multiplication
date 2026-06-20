from multiprocessing import Pool
import time

SIZE = 500

# Membuat matriks
A = [[1 for _ in range(SIZE)] for _ in range(SIZE)]
B = [[1 for _ in range(SIZE)] for _ in range(SIZE)]

def multiply_row(i):
    row = []
    for j in range(SIZE):
        total = 0
        for k in range(SIZE):
            total += A[i][k] * B[k][j]
        row.append(total)
    return row

if __name__ == "__main__":

    start = time.time()

    with Pool() as pool:
        C = pool.map(multiply_row, range(SIZE))

    end = time.time()

    print("Parallel Matrix Multiplication Selesai")
    print("Waktu Eksekusi:", round(end - start, 4), "detik")
    print("Contoh hasil C[0][0] =", C[0][0])