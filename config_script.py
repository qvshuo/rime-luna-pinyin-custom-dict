from datetime import datetime
from zoneinfo import ZoneInfo

from mw2fcitx.tweaks.moegirl import tweaks

exports = {
    "source": {
        "api_path": "https://wiki.biligame.com/ys/api.php",
        "kwargs": {
            "partial": "partial.json",
            "request_delay": 30,
            "user_agent": (
                "Mozilla/5.0 (iPhone; CPU iPhone OS 18_7 like Mac OS X) "
                "AppleWebKit/605.1.15 (KHTML, like Gecko) Version/27.2 Mobile/15E148 Safari/604.1"
            ),
        }
    },
    "tweaks": tweaks,
    "converter": {
        "use": "pypinyin",
        "kwargs": {}
    },
    "generator": [{
        "use": "rime",
        "kwargs": {
            "name": "yuanshen",
            "version": datetime.now(ZoneInfo("Asia/Shanghai")).strftime("%Y%m%d"),
            "output": "yuanshen.dict.yaml"
        }
    }]
}
