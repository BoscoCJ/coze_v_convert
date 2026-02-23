import re
from datetime import datetime

async def main(args: Args) -> Output:
    params = args.params
    
    video_info = params.get('video_info', {}) or {}
    analysis = params.get('analysis') or ""
    video_text = params.get('video_text') or ""
    rewrite_text = params.get('rewrite_text') or ""
    
    user = video_info.get('user', {}) or {}
    cover = video_info.get('cover', {}) or {}
    
    author_nickname = user.get('nickname', '') or ''
    sec_uid = user.get('userid', '') or ''
    
    video_url = video_info.get('master_url') 
    video_url = video_url if video_url else ''
    cover_url = cover.get('url')
    cover_url = cover_url if cover_url else ''
    
    liked_count = video_info.get('liked_count', 0)
    liked_count = liked_count if liked_count else 0
    collected_count = video_info.get('collected_count', 0)
    collected_count = collected_count if collected_count else 0
    comments_count = video_info.get('comments_count', 0)
    comments_count = comments_count if comments_count else 0
    
    display_title = video_info.get('display_title', '') or ''
    desc = video_info.get('desc', '') or ''
    create_time = video_info.get('create_time', '') or ''
    note_type = video_info.get('type', '') or ''
    content_type = "视频" if note_type == "video" else "图文"
    
    tags = re.findall(r'(#[^\s#]+)\[话题\]', desc)
    desc_clean = re.sub(r'#\w+\[话题\]\s*', '', desc)
    
    now_time = int(datetime.now().timestamp() * 1000)
    
    aweme_id = video_info.get('note_id') 
    
    fields = {
        "标题": display_title,
        "账号名称": author_nickname,
        "sec_uid": sec_uid,
        "自媒体平台": "小红书",
        "封面链接": cover_url,
        "内容形态": content_type,
        "作品描述": desc_clean,
        "作品标签": "".join(tags),
        "点赞数量": liked_count,
        "收藏数量": collected_count,
        "评论数量": comments_count,
        "原始文案": video_text,
        "二创改写": rewrite_text,
        "发布时间": create_time,
        "爆款分析": analysis,
        "抓取数据时间": now_time,
        "作品ID": aweme_id,
        "视频下载链接": video_url
    }
    
    records = [{"fields": fields}]
    ret: Output = {"records": records}
    return ret
