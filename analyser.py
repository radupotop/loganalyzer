import re
import statistics
from dataclasses import dataclass
from typing import Dict, Optional

from dbaccess import read_model
from dbmodel import AdvertiserModel, CampaignModel
from logmodels import LogCampaign, LogLine, RawLogLine

LOG_LINE_REGEX = re.compile(
    r"^(?P<ip>\d{1,3}\.\d{1,3}\.\d{1,3}\.\d{1,3})\s-\s(?P<user>\w+)\s\[(?P<date>\d{2}\/[a-zA-Z]{3}\/\d{4}:\d{2}:\d{2}:\d{2}\s\-\d{4})\]\s\"GET\s(?P<url>\/.+)\s(?P<httpproto>HTTP.+)\"\s(?P<httpstatus>\d{3})\s(?P<httpsize>\d+)"
)
URL_CAMP_REGEX = re.compile(
    r"campaign[:=](?P<id>\d{3}[a-z]{1}\d{1})"
)  # can be extended, will leave the ID format hard-coded for now


@dataclass
class AnalysedFile:
    advertiser_hits: Dict[str, int]
    """A map of advertiser name to number of lines per file"""

    advertiser_hits_avg: Optional[float]
    """The average number of lines per advertiser"""

    advertiser_hits_median: Optional[float]
    """The median (middle value) number of lines per advertiser"""

    campaign_hits: Dict[str, int]
    """A map of advertiser+campaign name to number of lines per file"""

    skipped_lines: int
    """Number of lines that could not be parsed"""

    total_lines: int
    """Total number of lines in the file"""


def logparser(filename: str):
    """
    Raw log parser
    """
    with open(filename) as fp:
        for line in fp:
            _line_match = RawLogLine(**LOG_LINE_REGEX.search(line).groupdict())
            _camp_match = None
            if hasattr(_line_match, 'url'):
                _camp_match = URL_CAMP_REGEX.search(_line_match.url)
            yield LogLine(
                line=_line_match,
                camp=LogCampaign(**_camp_match.groupdict()) if _camp_match else None,
            )


def get_datamap(lst) -> dict[str:dict]:
    """
    Build lookup table for models.

      dict(id: model)
    """
    return {i.id: i for i in lst}


def get_datalists():
    """
    Build models from the raw SQL results.
    Add related models to the campaign list.
    """
    adv_list = [AdvertiserModel(**d) for d in read_model('advertiser')]
    adv_map = get_datamap(adv_list)
    camp_list = [
        CampaignModel(c['id'], c['name'], adv_map[c['advertiser_id']])
        for c in read_model('campaign')
    ]
    return adv_list, camp_list


def filter_out_zero_values(_dict: dict):
    return dict(filter(lambda i: i[1] > 0, _dict.items()))


def analyse(filename: str) -> AnalysedFile:
    """
    Tie everything together.
    """
    adv_list, camp_list = get_datalists()
    camp_map = get_datamap(camp_list)

    advertiser_hits = {a.name: 0 for a in adv_list}
    campaign_hits = {f"{c.advertiser.name} {c.name}": 0 for c in camp_list}
    skipped_lines = 0
    total_lines = 0

    for lne in logparser(filename):
        total_lines += 1
        if lne.camp:
            _camp = camp_map[lne.camp.id]
            # print(_camp)
            advertiser_hits[_camp.advertiser.name] += 1
            campaign_hits[f"{_camp.advertiser.name} {_camp.name}"] += 1
        else:
            skipped_lines += 1

    advertiser_hits = filter_out_zero_values(advertiser_hits)
    campaign_hits = filter_out_zero_values(campaign_hits)

    anf = AnalysedFile(
        advertiser_hits=advertiser_hits,
        advertiser_hits_avg=sum(advertiser_hits.values()) / len(advertiser_hits),
        advertiser_hits_median=statistics.median(advertiser_hits.values()),
        campaign_hits=campaign_hits,
        skipped_lines=skipped_lines,
        total_lines=total_lines,
    )
    print(anf)
    return anf
