from datetime import datetime


async def main(args: Args) -> Output:
    params = args.params

    record_id = params.get("record_id", "")
    sec_user_id = params.get("sec_user_id", "")
    max_cursor = params.get("max_cursor", "")

    now_time = int(datetime.now().timestamp() * 1000)

    fields = {
        "账号编号": sec_user_id,
        "最后抓取数据时间": now_time,
        "上一次抓取标记": max_cursor,
    }

    records = [{"fields": fields, "record_id": record_id}]
    ret: Output = {"records": records}
    return ret
