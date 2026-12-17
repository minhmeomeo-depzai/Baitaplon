import random
import tkinter as tk
from tkinter import messagebox


DIFFICULTY_CLUES = {
    "Dễ": 40,
    "Trung bình": 32,
    "Khó": 24,
}


class SudokuGenerator:
    """Sinh bảng Sudoku đầy đủ và đề bài theo mức độ."""

    @staticmethod
    def is_valid(board: list[list[int]], row: int, col: int, num: int) -> bool:
        if num in board[row]:
            return False
        for r in range(9):
            if board[r][col] == num:
                return False
        box_r = (row // 3) * 3
        box_c = (col // 3) * 3
        for r in range(box_r, box_r + 3):
            for c in range(box_c, box_c + 3):
                if board[r][c] == num:
                    return False
        return True

    def _fill_board(self, board: list[list[int]]) -> bool:
        for r in range(9):
            for c in range(9):
                if board[r][c] == 0:
                    nums = list(range(1, 10))
                    random.shuffle(nums)
                    for num in nums:
                        if self.is_valid(board, r, c, num):
                            board[r][c] = num
                            if self._fill_board(board):
                                return True
                            board[r][c] = 0
                    return False
        return True

    def generate(self, clues: int = 32) -> tuple[list[list[int]], list[list[int]]]:
        solution = [[0] * 9 for _ in range(9)]
        self._fill_board(solution)

        puzzle = [row[:] for row in solution]
        positions = [(r, c) for r in range(9) for c in range(9)]
        random.shuffle(positions)

        cells_to_remove = max(0, min(81, 81 - clues))
        removed = 0
        for r, c in positions:
            if removed >= cells_to_remove:
                break
            if puzzle[r][c] != 0:
                puzzle[r][c] = 0
                removed += 1

        return puzzle, solution


class SudokuApp:
    def __init__(self, root: tk.Tk) -> None:
        self.root = root
        self.root.title("Sudoku - Tkinter")
        self.root.configure(bg="#f4f6f9")
        self.root.resizable(False, False)

        self.generator = SudokuGenerator()
        self.difficulty_var = tk.StringVar(value="Trung bình")
        self.status_var = tk.StringVar(value="Chọn số 1–9 hoặc gõ phím để chơi.")

        self.initial_board: list[list[int]] = [[0] * 9 for _ in range(9)]
        self.solution_board: list[list[int]] = [[0] * 9 for _ in range(9)]
        self.cells: list[list[tk.Label]] = []
        self.selected: tuple[int, int] | None = None

        self._build_ui()
        self.new_game()

    def _build_ui(self) -> None:
        top_frame = tk.Frame(self.root, bg="#f4f6f9", padx=12, pady=10)
        top_frame.pack(fill="x")

        tk.Label(
            top_frame,
            text="Độ khó:",
            font=("Segoe UI", 11, "bold"),
            bg="#f4f6f9",
            fg="#1f2937",
        ).pack(side="left", padx=(0, 6))

        diff_menu = tk.OptionMenu(
            top_frame,
            self.difficulty_var,
            *DIFFICULTY_CLUES.keys(),
            command=lambda _: self.new_game(),
        )
        diff_menu.config(font=("Segoe UI", 10), bg="white", relief="groove")
        diff_menu.pack(side="left")

        tk.Button(
            top_frame,
            text="Ván mới",
            font=("Segoe UI", 10, "bold"),
            bg="#2563eb",
            fg="white",
            activebackground="#1d4ed8",
            activeforeground="white",
            relief="flat",
            padx=12,
            pady=4,
            command=self.new_game,
        ).pack(side="right")

        # Khung lưới 9x9
        grid_container = tk.Frame(self.root, bg="#1f2937", padx=3, pady=3)
        grid_container.pack(padx=12)

        for br in range(3):
            for bc in range(3):
                block = tk.Frame(grid_container, bg="#1f2937", padx=1, pady=1)
                block.grid(row=br, column=bc, padx=1, pady=1)

        self.cells = [[None for _ in range(9)] for _ in range(9)]  # type: ignore

        for r in range(9):
            for c in range(9):
                br, bc = r // 3, c // 3
                sub_r, sub_c = r % 3, c % 3
                parent_block = grid_container.grid_slaves(row=br, column=bc)[0]

                cell_frame = tk.Frame(
                    parent_block,
                    width=52,
                    height=52,
                    bg="#ffffff",
                    highlightthickness=1,
                    highlightbackground="#cbd5e1",
                )
                cell_frame.grid(row=sub_r, column=sub_c, padx=1, pady=1)
                cell_frame.grid_propagate(False)

                lbl = tk.Label(
                    cell_frame,
                    text="",
                    font=("Segoe UI", 18, "bold"),
                    bg="#ffffff",
                    fg="#111827",
                )
                lbl.place(relx=0.5, rely=0.5, anchor="center")
                lbl.bind("<Button-1>", lambda _, row=r, col=c: self.select_cell(row, col))
                cell_frame.bind("<Button-1>", lambda _, row=r, col=c: self.select_cell(row, col))

                self.cells[r][c] = lbl

        # Bàn phím số 1-9 và Xóa
        keypad = tk.Frame(self.root, bg="#f4f6f9", padx=12, pady=10)
        keypad.pack(fill="x")

        for num in range(1, 10):
            tk.Button(
                keypad,
                text=str(num),
                font=("Segoe UI", 12, "bold"),
                width=3,
                bg="white",
                fg="#111827",
                activebackground="#e5e7eb",
                relief="groove",
                command=lambda n=num: self.set_number(n),
            ).pack(side="left", padx=2, expand=True)

        tk.Button(
            keypad,
            text="Xóa",
            font=("Segoe UI", 11, "bold"),
            width=4,
            bg="#fee2e2",
            fg="#991b1b",
            activebackground="#fecaca",
            relief="groove",
            command=lambda: self.set_number(0),
        ).pack(side="left", padx=(6, 0))

        # Thanh chức năng phụ
        actions = tk.Frame(self.root, bg="#f4f6f9", padx=12, pady=(0, 8))
        actions.pack(fill="x")

        tk.Button(
            actions,
            text="Gợi ý",
            font=("Segoe UI", 10, "bold"),
            bg="#059669",
            fg="white",
            activebackground="#047857",
            activeforeground="white",
            relief="flat",
            padx=10,
            pady=4,
            command=self.give_hint,
        ).pack(side="left", padx=(0, 6))

        tk.Button(
            actions,
            text="Kiểm tra",
            font=("Segoe UI", 10, "bold"),
            bg="#d97706",
            fg="white",
            activebackground="#b45309",
            activeforeground="white",
            relief="flat",
            padx=10,
            pady=4,
            command=self.check_board,
        ).pack(side="left", padx=(0, 6))

        tk.Button(
            actions,
            text="Đặt lại",
            font=("Segoe UI", 10),
            bg="#e5e7eb",
            fg="#1f2937",
            activebackground="#d1d5db",
            relief="flat",
            padx=10,
            pady=4,
            command=self.reset_board,
        ).pack(side="right")

        # Dòng trạng thái
        tk.Label(
            self.root,
            textvariable=self.status_var,
            font=("Segoe UI", 10),
            bg="#f4f6f9",
            fg="#4b5563",
            pady=4,
        ).pack(fill="x")

        # Gắn phím tắt
        self.root.bind("<Key>", self._on_key_press)
        self.root.bind("<Up>", lambda _: self._move_selection(-1, 0))
        self.root.bind("<Down>", lambda _: self._move_selection(1, 0))
        self.root.bind("<Left>", lambda _: self._move_selection(0, -1))
        self.root.bind("<Right>", lambda _: self._move_selection(0, 1))

    def new_game(self) -> None:
        clues = DIFFICULTY_CLUES.get(self.difficulty_var.get(), 32)
        puzzle, solution = self.generator.generate(clues=clues)
        self.initial_board = [row[:] for row in puzzle]
        self.solution_board = solution
        self.selected = (0, 0)

        for r in range(9):
            for c in range(9):
                val = puzzle[r][c]
                self.cells[r][c].config(text=str(val) if val != 0 else "")

        self.refresh_colors()
        self.status_var.set(f"Ván mới ({self.difficulty_var.get()}) - Chúc bạn giải thành công!")

    def reset_board(self) -> None:
        for r in range(9):
            for c in range(9):
                val = self.initial_board[r][c]
                self.cells[r][c].config(text=str(val) if val != 0 else "")
        self.refresh_colors()
        self.status_var.set("Đã đưa bảng về trạng thái ban đầu.")

    def select_cell(self, row: int, col: int) -> None:
        self.selected = (row, col)
        self.refresh_colors()

    def _move_selection(self, dr: int, dc: int) -> None:
        if self.selected is None:
            self.selected = (0, 0)
        else:
            r = (self.selected[0] + dr) % 9
            c = (self.selected[1] + dc) % 9
            self.selected = (r, c)
        self.refresh_colors()

    def _on_key_press(self, event: tk.Event) -> None:
        if event.char in "123456789":
            self.set_number(int(event.char))
        elif event.keysym in ("BackSpace", "Delete") or event.char == "0":
            self.set_number(0)

    def _get_current_board(self) -> list[list[int]]:
        board = [[0] * 9 for _ in range(9)]
        for r in range(9):
            for c in range(9):
                txt = self.cells[r][c].cget("text").strip()
                if txt.isdigit():
                    board[r][c] = int(txt)
        return board

    def set_number(self, num: int) -> None:
        if self.selected is None:
            return
        r, c = self.selected
        if self.initial_board[r][c] != 0:
            self.status_var.set("Ô đề bài cố định, không thể sửa.")
            return

        self.cells[r][c].config(text=str(num) if num != 0 else "")
        self.refresh_colors()
        self._check_win_if_complete()

    def give_hint(self) -> None:
        if self.selected is None:
            return
        r, c = self.selected
        if self.initial_board[r][c] != 0:
            self.status_var.set("Hãy chọn một ô trống hoặc ô bạn đã điền để nhận gợi ý.")
            return

        correct_val = self.solution_board[r][c]
        self.cells[r][c].config(text=str(correct_val))
        self.refresh_colors()
        self.status_var.set(f"Gợi ý: ô ({r + 1}, {c + 1}) là {correct_val}.")
        self._check_win_if_complete()

    def check_board(self) -> None:
        board = self._get_current_board()
        conflicts = self._find_conflicts(board)
        if conflicts:
            self.refresh_colors()
            self.status_var.set(f"Phát hiện {len(conflicts)} ô bị trùng/vi phạm quy tắc.")
            return

        if any(0 in row for row in board):
            self.refresh_colors()
            self.status_var.set("Các số hiện tại đều hợp lệ, hãy điền tiếp các ô trống.")
        else:
            self._check_win_if_complete()

    def _find_conflicts(self, board: list[list[int]]) -> set[tuple[int, int]]:
        conflicts: set[tuple[int, int]] = set()
        for r in range(9):
            for c in range(9):
                val = board[r][c]
                if val == 0:
                    continue
                # Kiểm tra hàng & cột
                for i in range(9):
                    if i != c and board[r][i] == val:
                        conflicts.add((r, c))
                        conflicts.add((r, i))
                    if i != r and board[i][c] == val:
                        conflicts.add((r, c))
                        conflicts.add((i, c))
                # Kiểm tra khối 3x3
                br, bc = (r // 3) * 3, (c // 3) * 3
                for rr in range(br, br + 3):
                    for cc in range(bc, bc + 3):
                        if (rr, cc) != (r, c) and board[rr][cc] == val:
                            conflicts.add((r, c))
                            conflicts.add((rr, cc))
        return conflicts

    def refresh_colors(self) -> None:
        board = self._get_current_board()
        conflicts = self._find_conflicts(board)
        sel_r, sel_c = self.selected if self.selected else (-1, -1)
        sel_val = board[sel_r][sel_c] if self.selected else 0

        for r in range(9):
            for c in range(9):
                lbl = self.cells[r][c]
                parent = lbl.master
                val = board[r][c]

                # Màu nền
                if (r, c) == (sel_r, sel_c):
                    bg = "#bfdbfe"
                elif sel_val != 0 and val == sel_val:
                    bg = "#dbeafe"
                elif self.selected is not None and (
                    r == sel_r
                    or c == sel_c
                    or (r // 3 == sel_r // 3 and c // 3 == sel_c // 3)
                ):
                    bg = "#f1f5f9"
                else:
                    bg = "#ffffff"

                # Màu chữ
                if (r, c) in conflicts:
                    fg = "#dc2626"
                    bg = "#fee2e2" if (r, c) != (sel_r, sel_c) else "#fecaca"
                elif self.initial_board[r][c] != 0:
                    fg = "#111827"
                else:
                    fg = "#1d4ed8"

                lbl.config(bg=bg, fg=fg)
                if isinstance(parent, tk.Frame):
                    parent.config(bg=bg)

    def _check_win_if_complete(self) -> None:
        board = self._get_current_board()
        if any(0 in row for row in board):
            return
        if not self._find_conflicts(board) and board == self.solution_board:
            self.status_var.set("Chúc mừng! Bạn đã hoàn thành bảng Sudoku.")
            messagebox.showinfo("Hoàn thành", "Bạn đã giải đúng toàn bộ bảng Sudoku!")


if __name__ == "__main__":
    root = tk.Tk()
    app = SudokuApp(root)
    root.mainloop()
root.mainloop()