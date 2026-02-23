async def main(args: Args) -> Output:
    params = args.params
    
    aweme_id = params.get('aweme_id', '')
    
    filter_obj = {
        "conjunction": "and",
        "conditions": [
            {
                "field_name": "作品ID",
                "operator": "is",
                "value": [str(aweme_id)]
            }
        ]
    }
    
    ret: Output = {"filter": filter_obj}
    return ret
