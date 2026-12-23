"""Independent ordered enumeration of the two rectangles at index 8."""
from heapq import heapify, heappop, heappush


def main():
    if not __debug__:
        raise SystemExit("Run without -O.")
    u,v = 1054,665
    assert u % 3 == 1 and (u+v)%3 == 0
    lim = (u+4)*v+(v+3)*u
    # Merge rows by the exact key (value,b). Compute counts before insertion.
    queue = [(j*u,j,0) for j in range(lim//u+1)]
    heapify(queue)
    count,L = [0]*3,[0]*4
    stats = [[0,0],[0,0]]
    while queue:
        value,b,a = heappop(queue)
        if value > lim:
            break
        c = (a-b)%3
        edge = 5 <= a < u+5 and b < 4
        bulk = a < u and 4 <= b < v+4
        if edge or bulk:
            row = stats[int(bulk)]
            row[0] += 1
            adjusted = [3*m-int(j==0) for j,m in enumerate(count)]
            if L[0]-L[1] == 2:
                adjusted[(L[0]-1)%3] -= 3
            elif (L[0]-L[1],L[1]-L[2],L[2]-L[3]) == (1,2,2):
                adjusted[L[0]%3] -= 3
            row[1] = max(row[1],max(adjusted)-min(adjusted))
        count[c] += 1
        if b < 4:
            L[b] += 1
        heappush(queue,(value+v,b,a+1))
    print("Index 8 direct row merge. Edge and bulk (count, maximum)",stats)
    assert stats == [[4*u,9],[u*v,13]]


if __name__ == "__main__":
    main()
