
import pytest
from pydantic import AnyUrl, ValidationError


def test_valid_github_url():
    url = AnyUrl("https://github.com/TanishBadhan")
    assert str(url) == "https://github.com/TanishBadhan"


def test_hostname_without_dot_is_valid():
    url = AnyUrl("https://githubcom/TanishBadhan")
    assert url.host == "githubcom"


def test_url_without_scheme_is_invalid(): # scheme here is : HTTPS, HTTP or other valid  sources 
    with pytest.raises(ValidationError):
        AnyUrl("githubcom/TanishBadhan")


def test_invalid_url_is_rejected():
    with pytest.raises(ValidationError):
        AnyUrl("not-a-url")
