"""The send confirmation shows everything that changes what is sent (#477)."""

from pathlib import Path

from apple_mail_fast_mcp.server import _build_draft_send_summary


def test_full_body_is_shown():
    body = "Thanks for the call today. " * 20 + "PS: see the attached file."
    summary = _build_draft_send_summary("fresh", ["a@example.com"], None, None, "Re: invoice", body)
    assert body in summary
    assert "..." not in summary


def test_attachments_and_sending_account_are_shown():
    summary = _build_draft_send_summary(
        "reply", ["a@example.com"], None, None, "Re: invoice", "See attached.",
        attachment_paths=["/Users/you/Documents/report.pdf", Path("/Users/you/.ssh/id_ed25519")],
        from_account="Work",
    )
    assert summary.startswith("Send this reply?")
    assert "From account: Work" in summary
    assert "Attachments (2):" in summary
    assert "/Users/you/Documents/report.pdf" in summary
    assert "/Users/you/.ssh/id_ed25519" in summary


def test_no_attachment_or_account_lines_when_unset():
    summary = _build_draft_send_summary("fresh", ["a@example.com"], None, None, "Hi", "Hello")
    assert "Attachments" not in summary
    assert "From account" not in summary
