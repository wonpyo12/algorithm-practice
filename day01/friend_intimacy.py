from collections import deque
fr_info = {

    'Summer': ['John', 'Justin', 'Mike'],

    'John':   ['Summer', 'Justin'],

    'Justin': ['John', 'Summer', 'Mike', 'May'],

    'Mike':   ['Summer', 'Justin'],

    'May':    ['Justin', 'Kim'],

    'Kim':    ['May'],

    'Tom':    ['Jerry'],

    'Jerry':  ['Tom'],

}


def print_all_friends(g, start):
    qu = []
    done = set()
    qu.append((start,0))
    done.add(start)
    while qu:
       (p,degree) = qu.pop(0)
       print(p,degree)
       for x in g[p]:
        if x not in done:
            qu.append((x,degree+1))
            done.add(x)

print("=== Summer의 모든 친구와 친밀도 ===")
print_all_friends(fr_info, 'Summer')

print("=== Jerry의 모든 친구와 친밀도 ===")
print_all_friends(fr_info, 'Jerry')
