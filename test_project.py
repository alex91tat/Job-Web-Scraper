import pytest
from bs4 import BeautifulSoup
from project import format_filters, parse_jobs, extract_jobs_details


def test_format_filters():
    expected_1 = {
        "q": "Python",
        "experienta": "100",
        "city_id": "5587"
    }

    expected_2 = {
        "q": None,
        "experienta": "300",
        "city_id": "8115"
    }

    assert format_filters("Python", "Cluj-Napoca", "1") == expected_1
    assert format_filters("", "Iasi", "3") == expected_2

    with pytest.raises(ValueError):
        format_filters("", "", "")


def test_parse_jobs():
    html_1 = """
    <ul>
        <li class="job">Job 1</li>
        <li class="job">Job 2</li>
        <li>Not a job</li>
    </ul>
    """
    
    html_2 = "<p>No jobs</p>"

    html_3 = """
    <ul>
        <li class="job">Job 1</li>
        <li class="job">Job 2</li>
        <li>Not a job</li>
        <li class="job">Job 3</li>
        <li class="job">Job 4</li>
        <li class="job">Job 5</li>
        <li class="job">Job 6</li>
        <li class="job">Job 7</li>
        <li class="job">Job 8</li>
        <li class="job">Job 9</li>
        <li class="job">Job 10</li>
    </ul>
    """

    assert len(parse_jobs(html_1)) == 2
    assert len(parse_jobs(html_2)) == 0
    assert len(parse_jobs(html_3)) == 7


def test_extract_jobs_details():
    html_1 = """
    <li class="job">
        <div class="job_header_title">
            <h3>Python Developer</h3>
            <strong>Cluj-Napoca | 2 zile</strong>
        </div>
        <ul class="job_requirements">
            <li><strong>Companie:</strong> Tech Solutions</li>
        </ul>
        <div class="job_header_buttons">
            <a href="https://example.com/job1" target="_blank">Apply</a>
        </div>
    </li>
    """
    soup_1 = BeautifulSoup(html_1, 'html.parser')
    card_list_1 = soup_1.find_all("li", class_="job")
    
    details_1 = extract_jobs_details(card_list_1)
    
    assert len(details_1) == 1
    assert details_1[0]["title"] == "Python Developer"
    assert details_1[0]["company"] == "Tech Solutions"
    assert details_1[0]["link"] == "https://example.com/job1"


    html_2 = """
    <li class="job">
        <div class="job_header_title">
            <h3>Data Analyst</h3>
            <strong>Bucuresti</strong>
        </div>
        <ul class="job_requirements"></ul>
        <div class="job_header_buttons"></div>
    </li>
    """
    soup_2 = BeautifulSoup(html_2, 'html.parser')
    card_list_2 = soup_2.find_all("li", class_="job")

    details_2 = extract_jobs_details(card_list_2)
    
    assert len(details_2) == 1
    assert details_2[0]["title"] == "Data Analyst"
    assert details_2[0]["location"] == "Bucuresti"
    assert details_2[0]["company"] == "N/A"  
    assert details_2[0]["link"] == "N/A"      