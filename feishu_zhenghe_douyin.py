from datetime import datetime

async def main(args: Args) -> Output:
    params = args.params
    
    video_info = params.get('video_info', {})
    analysis = params.get('analysis', "")
    video_text = params.get('video_text', "")
    rewrite_text = params.get('rewrite_text', "")
    
    ##视频下载url    
    video = video_info.get('video', {})
    video_url = video.get('play_addr', "")
    cover_url = video.get('cover', "")
    
    #点赞数、收藏数、评论数
    statistics = video_info.get('statistics', {})
    collect_count = statistics.get('collect_count', 0)
    comment_count = statistics.get('comment_count', 0)
    digg_count = statistics.get('digg_count', 0)
    
    #标签数组
    video_tag = video_info.get('video_tag', [])
    tag_names = [tag.get('tag_name', '') for tag in video_tag] if video_tag else []
    
    create_time = video_info.get('formatted_create_time', '')
    share_info = video_info.get('share_info', {})
    share_url = share_info.get('share_url', '')
    desc = video_info.get('desc', "")
    item_title = video_info.get('item_title', "")
    
    author = video_info.get('author', {})
    author_nickname = author.get('nickname', '')
    sec_uid = author.get('sec_uid', '')
    
    #作品ID
    aweme_id = video_info.get('aweme_id', "")
    
    
    def to_comma_string(value):
        if isinstance(value, list):
            return " ".join(f"#{item}" if not str(item).startswith("#") else str(item) for item in value if item is not None)
        elif isinstance(value, str):
            return value.strip()
        else:
            return str(value) if value is not None else ""
    
    tag_names_str = to_comma_string(tag_names)
    
    now_time = int(datetime.now().timestamp() * 1000)
    
    fields = {
        "标题": item_title,
        "账号名称": author_nickname,
        "封面链接": cover_url,  
        "内容形态": "短视频",
        "作品描述": desc,
        "自媒体平台": "抖音",
        "作品标签": tag_names_str,
        "点赞数量": digg_count,
        "收藏数量": collect_count,
        "评论数量": comment_count,
        "原始文案": video_text,
        "发布时间": create_time,
        "爆款分析": analysis,
        "二创改写": rewrite_text,
        "视频下载链接": video_url,
        "抓取数据时间": now_time,
        "作品ID": aweme_id,
        "sec_uid": sec_uid
    }
    
    records = [{"fields": fields}]
    ret: Output = {"records": records}
    return ret