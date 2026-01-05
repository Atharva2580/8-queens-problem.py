def print_solution(board):
	for row in board:
		print(" ".join(["Q" if cell else "." for cell in row]))
	print()

def is_safe(board, row, col):

	if any(board[i][col] for i in range(row)):
		return False

	i, j = row - 1, col - 1
	while i >= 0 and j >= 0:
		if board[i][j]:
			return False
		i -= 1
		j -= 1

	i, j = row - 1, col + 1
	while i >= 0 and j < len(board):
		if board[i][j]:
			return False
		i -= 1
		j += 1
	return True

def solve_n_queens(board, row):
	if row == len(board):
		print_solution(board)
		return

	for col in range(len(board)):
		if is_safe(board, row, col):
			board[row][col] = True
			solve_n_queens(board, row + 1)
			board[row][col] = False

def n_queens(size):
	board = [[False] * size for _ in range(size)]
	solve_n_queens(board, 0)

if __name__ == "__main__":
	try:
		size = int(input("Enter the size of the chessboard (N): "))
		n_queens(size)
	except ValueError:
		print("Invalid input. Please enter a number.")