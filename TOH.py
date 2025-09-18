def toh(n, src, trgt, aux):
    if n == 1:
        print(f"Move disk 1 from {src} to {trgt}")
        return
    toh(n - 1, src, aux, trgt)
    print(f"Move disk {n} from {src} to {trgt}")
    toh(n - 1, aux, trgt, src)

print('Tower of Hanoi')
dsk = int(input("Enter number of disks for Tower of Hanoi: "))
toh(dsk, 'A', 'C', 'B')