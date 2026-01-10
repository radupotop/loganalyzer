from dataclasses import dataclass


@dataclass
class LogCampaign:
    id: str


@dataclass
class RawLogLine:
    ip: str
    user: str
    date: str
    url: str
    httpproto: str
    httpstatus: int
    httpsize: int


@dataclass
class LogLine:
    line: RawLogLine
    camp: LogCampaign
