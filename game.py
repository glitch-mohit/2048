import random
import os

def start_game():
    """Initializes a 4x4 grid with all zeros."""
    mat = []
    for i in range(4):
        mat.append([0] * 4)
    return mat

def add_new_2(mat):
    """Adds a '2' to a random empty cell on the board."""
    # Find all empty cells
    empty_cells = []
    for r in range(4):
        for c in range(4):
            if mat[r][c] == 0:
                empty_cells.append((r, c))

    if not empty_cells:
        return mat # No space to add a new number

    r, c = random.choice(empty_cells)
    mat[r][c] = 2
    return mat

def reverse(mat):
    """Reverses each row of the grid."""
    new_mat = []
    for i in range(4):
        new_mat.append(mat[i][::-1])
    return new_mat

def transpose(mat):
    """Transposes the grid (rows become columns and vice versa)."""
    new_mat = []
    for i in range(4):
        new_mat.append([])
        for j in range(4):
            new_mat[i].append(mat[j][i])
    return new_mat

def compress(mat):
    """Slides all non-zero numbers to the left in each row."""
    new_mat = []
    for row in mat:
        new_row = [i for i in row if i != 0]
        new_row += [0] * (4 - len(new_row))
        new_mat.append(new_row)
    return new_mat

def merge(mat):
    """Merges adjacent, identical, non-zero numbers in each row."""
    score = 0
    for i in range(4):
        for j in range(3):
            if mat[i][j] == mat[i][j + 1] and mat[i][j] != 0:
                mat[i][j] *= 2
                score += mat[i][j]
                mat[i][j + 1] = 0
    return mat, score

def move_left(grid):
    """Performs the 'left' move."""
    new_grid = compress(grid)
    new_grid, score = merge(new_grid)
    new_grid = compress(new_grid)
    return new_grid, score

def move_right(grid):
    """Performs the 'right' move."""
    reversed_grid = reverse(grid)
    new_grid, score = move_left(reversed_grid)
    final_grid = reverse(new_grid)
    return final_grid, score

def move_up(grid):
    """Performs the 'up' move."""
    transposed_grid = transpose(grid)
    new_grid, score = move_left(transposed_grid)
    final_grid = transpose(new_grid)
    return final_grid, score

def move_down(grid):
    """Performs the 'down' move."""
    transposed_grid = transpose(grid)
    new_grid, score = move_right(transposed_grid)
    final_grid = transpose(new_grid)
    return final_grid, score

def get_current_state(mat):
    """Checks if the game is LOST or NOT OVER."""
    # Check for empty cells first
    for i in range(4):
        for j in range(4):
            if mat[i][j] == 0:
                return 'GAME NOT OVER'
    
    # If no empty cells, check for possible merges
    for i in range(3):
        for j in range(3):
            if mat[i][j] == mat[i+1][j] or mat[i][j] == mat[i][j+1]:
                return 'GAME NOT OVER'
    
    # Check right edge
    for j in range(3):
        if mat[3][j] == mat[3][j+1]:
            return 'GAME NOT OVER'
    
    # Check bottom edge
    for i in range(3):
        if mat[i][3] == mat[i+1][3]:
            return 'GAME NOT OVER'
    
    return 'LOST'

def calculate_score(mat):
    """Calculate the current score by summing all tiles."""
    return sum(sum(row) for row in mat)

def print_board(mat, score=0, moves=0):
    """Clears the screen and prints the board for a better user experience."""
    os.system('cls' if os.name == 'nt' else 'clear')
    print("="*40)
    print(f"Score: {score} | Moves: {moves}")
    print("="*40)
    for row in mat:
        print(" ".join([f"{num:^5}" for num in row]))
    print("="*40)
    print("\nControls: (W) Up | (S) Down | (A) Left | (D) Right | (Q) Quit")

# Main game loop
if __name__ == "__main__":
    mat = start_game()
    add_new_2(mat)
    add_new_2(mat)
    
    score = 0
    moves = 0

    while True:
        print_board(mat, score, moves)
        state = get_current_state(mat)
        if state != 'GAME NOT OVER':
            print(f"\nGame Over! No more moves possible!")
            print(f"Final Score: {score}")
            print(f"Total Moves: {moves}")
            break

        move = input("Enter your move: ").lower()
        if move not in ['w', 'a', 's', 'd', 'q']:
            continue
        if move == 'q':
            print(f"\nThanks for playing!")
            print(f"Final Score: {score}")
            print(f"Total Moves: {moves}")
            break

        old_mat = [row[:] for row in mat] # Make a copy
        move_score = 0

        if move == 'w':
            mat, move_score = move_up(mat)
        elif move == 's':
            mat, move_score = move_down(mat)
        elif move == 'a':
            mat, move_score = move_left(mat)
        elif move == 'd':
            mat, move_score = move_right(mat)

        # Add a new '2' only if the board has changed
        if mat != old_mat:
            add_new_2(mat)
            score += move_score
            moves += 1