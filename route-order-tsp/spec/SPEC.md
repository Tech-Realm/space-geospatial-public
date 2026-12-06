# Order delivery stops into a short round trip with nearest-neighbour plus 2-opt improvement

## Goal

Order delivery stops into a short round trip with nearest-neighbour plus 2-opt improvement.

## Steps

1. List the depot first, then stops.
2. Run route.py for a straight-line order.
3. For real road order and ETAs use OSRM/Valhalla (maps space) with this order as a start.

## Edge cases

- Time windows and vehicle capacity need a real VRP solver (OR-Tools).
- Over ~200 stops 2-opt gets slow in pure Python.

## Don'ts

- Don't promise ETAs from straight-line km.

## Routes (free first)

1. `python-stdlib`: `code/route.py` (no install).
2. `ortools` (free): Google OR-Tools for VRP with capacity/time windows (pip install ortools)
