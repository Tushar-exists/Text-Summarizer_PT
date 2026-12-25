from app import build, summarise

TEXT = (
    "The Delhi Metro opened in 2002 and now carries millions of passengers every day. "
    "It connects the city with Gurugram, Noida and Faridabad, and has cut traffic on "
    "several of the busiest roads in the region."
)


def test_real_model():
    build()
    summary = summarise(TEXT)
    print("SUMMARY:", summary)
    assert summary and len(summary) < len(TEXT)
    assert summarise(" ") == ""
