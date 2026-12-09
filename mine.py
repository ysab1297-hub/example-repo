def mine(grid):
    rows = len(grid)
    cols = len(grid[0])


    output_grid = []
    for r in range(rows):
        rowlist = []
        for c in range(cols):
            rowlist.append(0)
        output_grid.append(rowlist)

    for r in range(rows):
        for c in range(cols):

            if grid[r][c] == "#":
                output_grid[r][c] = "#"


            else:
                mine_count = 0

                if r - 1 >= 0 and grid [r - 1][c] == "#":
                    mine_count += 1
                if r + 1 < rows and grid[r + 1][c] == "#":
                    mine_count += 1
                if c - 1 >= 0 and grid[r][c - 1] == "#":
                    mine_count += 1
                if c + 1 < cols and grid[r] [c + 1] == "#":
                    mine_count += 1
                if r - 1 >= 0 and c - 1 >= 0 and grid[ r - 1 ] [c - 1] == "#":
                    mine_count += 1
                if r - 1 >= 0 and c + 1 < cols and grid [ r - 1][c + 1] == "#":
                    mine_count += 1
                if r + 1 < rows and c + 1 < cols and grid [ r + 1][c + 1 ] == "#":
                    mine_count += 1
                if r + 1 < rows and c - 1 >= 0 and grid[r + 1][c - 1 ] == "#":
                    mine_count += 1

                output_grid[r][c] = mine_count

    return output_grid

if __name__ == "__main__":  # <-- Removed the space inside the quotes here
    testinput = [ 
                ["-", "-", "-", "#", "#"],
                [ "-", "#", "-", "-", "-"],
                ["-", "-", "#", "-", "-"],
                [ "-", "#", "#", "-", "-"],
                ["-", "-", "-", "-", "-"]
    ]

    result = mine(testinput)

    for row in result:
        print(row)


        # use python3 "/Users/yusufabul-hajj/Desktop/U of C Software Engineering/mine.py"