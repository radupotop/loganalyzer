import pytest
import sqlite3

from analyser import analyse, AnalysedFile


@pytest.fixture(autouse=True)
def populate_db():
    con = sqlite3.connect('campaigns.db')

    with open('database.sql', 'r') as sql_file:
        sql = sql_file.read()

    cursor = con.cursor()
    cursor.executescript(sql)
    cursor.close()

    con.commit()
    con.close()


def test_analyse_access_log():
    assert analyse('access.log') == AnalysedFile(
        advertiser_hits={
            'ACME': 5,
            'Aperture Science': 20,
            'Weyland-Yutani': 2,
        },
        advertiser_hits_avg=9,
        advertiser_hits_median=5,
        campaign_hits={
            'ACME Anvils': 3,
            'ACME Pianos': 2,
            'Aperture Science Sentry Turrets': 2,
            'Aperture Science Material Emancipation Grills': 3,
            'Aperture Science Weighted Companion Cubes': 15,
            'Weyland-Yutani Walter-6 Synthetics': 1,
            'Weyland-Yutani Bio-Weapons Division': 1,
        },
        skipped_lines=3,
        total_lines=30,
    )
