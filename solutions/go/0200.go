package main

// 200. 岛屿数量
// 洪水填充：逐格扫描，遇到 '1' 说明碰到一座新岛，计数 +1，
// 然后从它出发把上下左右连通的 '1' 全部改成 '0'（"淹掉"整座岛），之后不会再被重复计数。
// 网格最大 300×300，全是陆地时递归 DFS 深度可达 9 万层，所以用显式栈代替递归。
// 入栈时就置 '0'，保证每格最多入栈一次。直接修改 grid 省去 visited 数组。
// 时间 O(mn)，空间 O(mn)（栈的最坏情况）。
func numIslands(grid [][]byte) int {
	m, n := len(grid), len(grid[0])
	dirs := [4][2]int{{-1, 0}, {1, 0}, {0, -1}, {0, 1}}
	count := 0
	stack := make([]int, 0, 64) // 坐标压成 r*n+c，栈在各座岛之间复用
	for i := 0; i < m; i++ {
		for j := 0; j < n; j++ {
			if grid[i][j] != '1' {
				continue
			}
			count++
			grid[i][j] = '0'
			stack = append(stack[:0], i*n+j)
			for len(stack) > 0 {
				cell := stack[len(stack)-1]
				stack = stack[:len(stack)-1]
				r, c := cell/n, cell%n
				for _, d := range dirs {
					nr, nc := r+d[0], c+d[1]
					if nr >= 0 && nr < m && nc >= 0 && nc < n && grid[nr][nc] == '1' {
						grid[nr][nc] = '0'
						stack = append(stack, nr*n+nc)
					}
				}
			}
		}
	}
	return count
}
