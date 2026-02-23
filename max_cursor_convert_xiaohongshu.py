async def main(args: Args) -> Output:
    params = args.params
    max_cursor = params.get("max_cursor", "")

    if max_cursor == "0":
        max_cursor = "null"

    ret: Output = {"max_cursor": max_cursor}
    return ret
