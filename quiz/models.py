import unicodedata
from django.db import models


# ========================================
# 入力された回答の表記を統一する処理
# ========================================

def normalize(value):
    value = unicodedata.normalize("NFKC", value).casefold()

    return "".join(value.split()).translate(
        str.maketrans("", "", "・-‐")
    )


# ========================================
# 問題モデル
# ========================================

class Question(models.Model):

    # カテゴリー名
    category = models.CharField(
        "分野",
        max_length=50
    )

    # 問題文
    prompt = models.TextField(
        "問題"
    )

    # 正解
    answer = models.CharField(
        "正解",
        max_length=100
    )

    # 別の正解表記
    aliases = models.JSONField(
        "別解",
        default=list,
        blank=True
    )

    # 選択肢
    choices = models.JSONField(
        "選択肢"
    )

    # 解説
    detail = models.TextField(
        "解説"
    )

    # 出典資料
    source = models.CharField(
        "出典",
        max_length=100
    )

    # 入力された回答の正誤判定
    def accepts(self, value):
        return normalize(value) in {
            normalize(a)
            for a in [self.answer, *self.aliases]
        }

    # 管理画面で問題文を表示
    def __str__(self):
        return self.prompt


# ========================================
# クイズ挑戦モデル
# ========================================

class Round(models.Model):

    # プレイヤー識別情報
    owner = models.CharField(
        "プレイヤー",
        max_length=64
    )

    # 出題モード（選択式・入力式）
    mode = models.CharField(
        max_length=10
    )

    # 挑戦するカテゴリー
    category = models.CharField(
        max_length=50
    )

    # 出題する問題のID一覧
    items = models.JSONField()

    # 挑戦開始日時
    created = models.DateTimeField(
        auto_now_add=True
    )


# ========================================
# 回答履歴モデル
# ========================================

class Attempt(models.Model):

    # どのクイズに挑戦したか
    game = models.ForeignKey(
        Round,
        on_delete=models.CASCADE,
        related_name="attempts"
    )

    # どの問題に回答したか
    question = models.ForeignKey(
        Question,
        on_delete=models.PROTECT
    )

    # 正解・不正解
    correct = models.BooleanField()

    # 回答日時
    created = models.DateTimeField(
        auto_now_add=True
    )

    # 同じ挑戦での二重回答を防止
    class Meta:
        unique_together = ("game", "question")