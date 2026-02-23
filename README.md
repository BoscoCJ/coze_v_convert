# Coze 工作流数据转换工具

专为 Coze 工作流设计的 Python 数据转换脚本集合，用于处理和重组来自不同社交媒体平台的数据。

## 功能概述

这组脚本主要用于将抖音、小红书等平台的原始数据转换为飞书多维表格兼容的数据格式，方便数据管理和分析。

## 脚本说明

| 脚本 | 功能 |
|------|------|
| `feishu_zhenghe_douyin.py` | 将抖音视频数据转换为飞书记录格式 |
| `feishu_zhenghe_xiaohonghsu.py` | 将小红书笔记数据转换为飞书记录格式 |
| `feishu_filter.py` | 根据作品 ID 生成飞书过滤条件 |
| `modfiy_bozhu.py` | 更新博主账号的抓取时间信息 |
| `max_cursor_convert.py` | 将 max_cursor 字符串转换为整数 |
| `max_cursor_convert_xiaohongshu.py` | 小红书 max_cursor 格式转换 |

## 使用方式

这些脚本设计为在 Coze 工作流的代码块中运行，接收 `args.params` 作为输入参数，返回标准化的输出对象。

### 基本结构

```python
async def main(args: Args) -> Output:
    params = args.params
    # 处理逻辑
    ret: Output = {"key": value}
    return ret
```

### 输入参数示例

```python
{
    "video_info": {...},
    "analysis": "爆款分析内容",
    "video_text": "原始文案",
    "rewrite_text": "二创改写"
}
```

### 输出格式

转换后的数据统一输出为飞书多维表格记录格式：

```python
{
    "records": [
        {
            "fields": {
                "标题": "...",
                "账号名称": "...",
                "自媒体平台": "抖音/小红书",
                ...
            }
        }
    ]
}
```

## 数据字段

转换后的统一字段包括：

- 标题、账号名称、sec_uid
- 自媒体平台（抖音/小红书）
- 封面链接、视频下载链接
- 内容形态（短视频/图文）
- 作品描述、作品标签
- 点赞数量、收藏数量、评论数量
- 原始文案、二创改写
- 爆款分析、发布时间、抓取数据时间、作品ID

## 依赖

- Python 3.x
- Coze 工作流环境

## 许可证

MIT License
