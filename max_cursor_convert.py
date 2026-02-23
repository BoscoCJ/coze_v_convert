async def main(args: Args) -> Output:
    params = args.params
    max_cursor = params.get("max_cursor", "")

    try:
        max_cursor_int = int(max_cursor)
    except (ValueError, TypeError):
        max_cursor_int = 0

    ret: Output = {"max_cursor": max_cursor_int}
    return ret
