from dataclasses import dataclass, field


TREE_LIMIT = 9


@dataclass
class Node:
    index: int | None
    value: int | None
    children: list["Node"] = field(default_factory=list)


def read_input() -> list[int]:
    while True:
        input_text = input("Masukkan deretan angka (pisahkan dengan spasi): ").strip()

        if not input_text:
            print("Input tidak boleh kosong, coba lagi!")
            continue

        input_split = input_text.split()

        try:
            input_int = [int(x) for x in input_split]
            return input_int
        except ValueError:
            print("Input tidak valid, coba lagi!")


def define_children(deret: list[int], start: int, min_value: int | None) -> list[Node]:
    children_list: list[Node] = []

    for j in range(start, len(deret)):
        if min_value is None or deret[j] > min_value:
            new_node = Node(
                index=j,
                value=deret[j],
                children=define_children(deret, j + 1, deret[j]),
            )
            children_list.append(new_node)

    return children_list


def build_tree(deret: list[int]) -> Node:
    return Node(
        index=None,
        value=None,
        children=define_children(deret, 0, None),
    )


def search_lis(root: Node) -> list[list[int]]:
    lis_result: list[list[int]] = []
    length_best = 0

    def dfs(node: Node, path_now: list[int]) -> None:
        nonlocal length_best

        if node.value is not None:
            path_now.append(node.value)

        if not node.children:
            length_now = len(path_now)
            if length_now > length_best:
                length_best = length_now
                lis_result.clear()
                lis_result.append(path_now.copy())
            elif length_now == length_best and length_now > 0:
                lis_result.append(path_now.copy())
        else:
            for child in node.children:
                dfs(child, path_now)

        if node.value is not None:
            path_now.pop()

    dfs(root, [])
    return lis_result


def dp_lis(deret: list[int]) -> list[int]:
    n = len(deret)
    path_length: list[int] = [1] * n
    prev: list[int | None] = [None] * n

    for i in range(n):
        for j in range(i):
            if deret[j] < deret[i] and path_length[j] + 1 > path_length[i]:
                path_length[i] = path_length[j] + 1
                prev[i] = j

    last_idx = 0
    for i in range(1, n):
        if path_length[i] > path_length[last_idx]:
            last_idx = i

    result: list[int] = []
    curr: int | None = last_idx
    while curr is not None:
        result.append(deret[curr])
        curr = prev[curr]

    result.reverse()
    return result


def count_tree_height(node: Node, height_memo: dict[int, int]) -> int:
    if not node.children:
        height_memo[id(node)] = 0
        return 0

    max_depth = max(count_tree_height(child, height_memo) for child in node.children)
    height = 1 + max_depth
    height_memo[id(node)] = height
    return height


def print_tree(root: Node) -> None:
    height_memo: dict[int, int] = {}
    lis_length = count_tree_height(root, height_memo)

    print("root")

    def print_recursive(node: Node, prefix: str, is_last: bool, depth: int) -> None:
        connector = "`-- " if is_last else "|-- "
        is_lis = (depth + height_memo[id(node)]) == lis_length and lis_length > 0
        lis_indicator = " *" if is_lis else ""

        print(f"{prefix}{connector}{node.value}{lis_indicator}")

        prefix_child = prefix + ("    " if is_last else "|   ")
        child_count = len(node.children)

        for idx, child in enumerate(node.children):
            print_recursive(child, prefix_child, idx == child_count - 1, depth + 1)

    child_root_count = len(root.children)
    for idx, child in enumerate(root.children):
        print_recursive(child, "", idx == child_root_count - 1, 1)


def repeat() -> bool:
    while True:
        is_repeat = input("\nIngin mencoba deret baru? (y/n): ").strip().lower()
        if is_repeat in ("y", "ya"):
            print("-" * 50)
            return True
        if is_repeat in ("n", "no"):
            return False
        print("Pilihan salah. Ketik 'y' untuk mengulang atau 'n' untuk berhenti.")


def main() -> None:
    while True:
        deret = read_input()
        n = len(deret)

        print(f"\nDeret input (n: {n}): {deret}")

        if n <= TREE_LIMIT:
            root = build_tree(deret)
            all_lis_result = search_lis(root)

            print(f"Panjang LIS: {len(all_lis_result[0])}")
            print(f"Semua LIS yang ditemukan ({len(all_lis_result)})")
            for idx, lis in enumerate(all_lis_result, start=1):
                print(f" {idx}. {lis}")

            print("\nStruktur Tree:")
            print_tree(root)
        else:
            ex_list = dp_lis(deret)
            print(f"\nUkuran deret (n = {n}) melebihi batas TREE_LIMIT = {TREE_LIMIT}.")
            print("Tree tidak dibangun/ditampilkan karena ukurannya terlalu besar.")
            print(f"Panjang LIS      : {len(ex_list)}")
            print(f"Contoh LIS (DP)  : {ex_list}")

        if not repeat():
            print("Program selesai.")
            break


if __name__ == "__main__":
    main()