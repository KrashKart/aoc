lazy from .api import board_median, fetch_answers, fetch_input, global_cutoffs, personal_stats, private_leaderboard, star_times
from .graphs import (UnionFind, all_shortest_paths, astar, bfs, components, dijkstra, dijkstra_all, on_shortest_paths,
                     reconstruct, topo_sort)
from .grid import DIRMAP, DIRS4, DIRS8, adj4, flat, in_bounds, nbr4_fn, plot_grid
from .core import (bisect_pred, crt, find_cycle, infer_day, infer_year, input_path, manhattan, merge_intervals,
                   picks_interior, printParts, readFile, readRaw, rmap, shoelace, sign, solve_linear, timeFunction, transpose,
                   windows)
