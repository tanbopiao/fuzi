"""付梓 —— 发布线算子 v1

道统出处：古者刻书先刻梓木字版，故谓刊印为「付梓」。
陆游《老学庵笔记》有「至今传以为玩」之刻本流传之谓。

工程映射：体系发布线层。内容付梓发布，得发布回执；
同内容同渠道不重发，异渠道不相碍。

铭文：付梓刊行，一回一据。
"""

from __future__ import annotations

import copy
import hashlib
from typing import Any, Dict, List


class FuziError(Exception):
    """付梓算子业务异常。"""


class FuziPress:
    """付梓坊：发布回执与去重。

    - publish：付梓发布（内容与渠道不可空），得回执；
      同内容同渠道不重发。
    - receipt：按回执号查回执。
    - published：查某内容某渠道是否已发布。
    """

    def __init__(self) -> None:
        self.receipts: List[Dict[str, Any]] = []
        self._keys: set = set()
        self.events: List[Dict[str, Any]] = []

    def _log(self, kind: str, detail: Dict[str, Any]) -> None:
        self.events.append({"kind": kind, "detail": detail})

    @staticmethod
    def content_digest(content: str) -> str:
        """内容摘要（SHA-256，去首尾空白后取）。"""
        return hashlib.sha256(content.strip().encode("utf-8")).hexdigest()

    def publish(self, content: str, channel: str) -> Dict[str, Any]:
        """付梓发布。同内容同渠道不重发。"""
        if not content.strip() or not channel.strip():
            raise FuziError("内容与渠道不可为空")
        digest = self.content_digest(content)
        key = (digest, channel.strip())
        if key in self._keys:
            self._log("deduped", {"channel": channel.strip()})
            raise FuziError("同内容同渠道已付梓，不重发")
        self._keys.add(key)
        receipt = {"no": len(self.receipts), "digest": digest,
                   "channel": channel.strip()}
        self.receipts.append(receipt)
        self._log("published", {"no": receipt["no"],
                                "channel": channel.strip()})
        return dict(receipt)

    def receipt(self, no: int) -> Dict[str, Any]:
        """按回执号查回执。越界即拒。"""
        if not 0 <= no < len(self.receipts):
            raise FuziError(f"回执号 {no} 不在坊册之内")
        return copy.deepcopy(self.receipts[no])

    def published(self, content: str, channel: str) -> bool:
        """查某内容某渠道是否已发布。"""
        if not channel.strip():
            raise FuziError("渠道不可为空")
        return (self.content_digest(content), channel.strip()) in self._keys

    def ledger(self) -> List[Dict[str, Any]]:
        """导出事件留痕（只读深拷贝）。"""
        return copy.deepcopy(self.events)
