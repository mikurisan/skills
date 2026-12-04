"""实验 01: 用两条温度记录核对平均变化率. 只用 Python 标准库."""
import argparse


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--start", nargs=2, type=float, default=(0, 24), metavar=("MIN", "CELSIUS"),
                        help="起点记录的时间和温度 (默认: 0 24)")
    parser.add_argument("--end", nargs=2, type=float, default=(3, 18), metavar=("MIN", "CELSIUS"),
                        help="终点记录的时间和温度 (默认: 3 18)")
    args = parser.parse_args()
    (start_min, start_c), (end_min, end_c) = args.start, args.end
    if end_min == start_min:
        parser.error("两条记录的时间相同, 无法计算平均变化率")
    print(f"温差: {end_c:g} - {start_c:g} = {end_c - start_c:g} °C")
    print(f"间隔: {end_min:g} - {start_min:g} = {end_min - start_min:g} min")
    print(f"平均变化率: {(end_c - start_c) / (end_min - start_min):.1f} °C/min")


if __name__ == "__main__":
    main()
