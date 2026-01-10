from dataclasses import dataclass


@dataclass
class AdvertiserModel:
    id: str
    name: str


@dataclass
class CampaignModel:
    id: str
    name: str
    advertiser: AdvertiserModel
