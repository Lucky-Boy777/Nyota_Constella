from django.contrib import admin
from .models import Question, Round, Attempt


# ========================================
# 問題管理画面
# ========================================

@admin.register(Question)
class QuestionAdmin(admin.ModelAdmin):

    # 一覧画面に表示する項目
    list_display = (
        "id",
        "category",
        "prompt",
        "answer",
        "source",
    )

    # 絞り込み機能
    list_filter = (
        "category",
        "source",
    )

    # 検索機能
    search_fields = (
        "prompt",
        "answer",
    )

    # 1ページに表示する問題数
    list_per_page = 30

    # ID順に並べる
    ordering = ("id",)


# ========================================
# クイズ挑戦履歴の管理画面
# ========================================

@admin.register(Round)
class RoundAdmin(admin.ModelAdmin):

    list_display = (
        "id",
        "mode",
        "category",
        "created",
    )

    list_filter = (
        "mode",
        "category",
    )

    ordering = ("-created",)


# ========================================
# 回答履歴の管理画面
# ========================================

@admin.register(Attempt)
class AttemptAdmin(admin.ModelAdmin):

    list_display = (
        "id",
        "game",
        "question",
        "correct",
        "created",
    )

    list_filter = (
        "correct",
    )

    ordering = ("-created",)