from __future__ import annotations

from pydantic import BaseModel, Field


class ResearchJobCreate(BaseModel):
    topic: str = Field(min_length=3, max_length=300)
    extract_transcripts: bool = True


class UnifiedResearchJobCreate(BaseModel):
    topic: str = Field(min_length=3, max_length=300)
    source_job_ids: list[str] = Field(min_length=1, max_length=8)
    report_title: str | None = Field(default=None, max_length=200)
    report_style: str = Field(default="informational", max_length=50)
    formats: list[str] = Field(default_factory=lambda: ["md", "html", "json"])
    include_appendix: bool = True


class UnifiedResearchRunCreate(BaseModel):
    topic: str = Field(min_length=3, max_length=300)
    use_youtube: bool = True
    use_reddit: bool = True
    use_web: bool = True
    use_docs: bool = True
    use_local_cache: bool = True
    extract_transcripts: bool = True
    reddit_subreddit: str | None = Field(default=None, max_length=80)
    reddit_sort: str = Field(default="relevance", max_length=20)
    reddit_time_range: str = Field(default="year", max_length=20)
    reddit_retry_on_fail: bool = True
    reddit_max_deep_passes: int = Field(default=2, ge=0, le=4)
    report_title: str | None = Field(default=None, max_length=200)
    report_style: str = Field(default="informational", max_length=50)
    formats: list[str] = Field(default_factory=lambda: ["md", "html", "json"])
    include_appendix: bool = True
