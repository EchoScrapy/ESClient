from dataclasses import dataclass, asdict
from typing import Optional, Dict, Any


@dataclass
class BaseTask:
    type: str

    def to_dict(self) -> Dict[str, Any]:
        return {k: v for k, v in asdict(self).items() if v is not None}


@dataclass
class ImageToTextTask(BaseTask):
    body: str

    def __init__(self, body: str):
        super().__init__('ImageToTextTask')
        self.body = body


@dataclass
class TikTok3DTask(BaseTask):
    challenge: Dict[str, Any]

    def __init__(self, challenge: Dict[str, Any]):
        super().__init__('TikTok3DTask')
        self.challenge = challenge


@dataclass
class CastleAndroidTask(BaseTask):
    publishableKey: str
    appName: str
    appVersion: str
    appBuild: Optional[str] = None
    clientId: Optional[str] = None
    device: Optional[Dict[str, Any]] = None

    def __init__(self, publishable_key: str, app_name: str, app_version: str,
                 app_build: Optional[str] = None, client_id: Optional[str] = None,
                 device: Optional[Dict[str, Any]] = None):
        super().__init__('CastleAndroidTask')
        self.publishableKey = publishable_key
        self.appName = app_name
        self.appVersion = app_version
        self.appBuild = app_build
        self.clientId = client_id
        self.device = device


@dataclass
class AkamaiTaskProxyLess(BaseTask):
    target_url: str
    proxy: Optional[str] = None
    akamai_js_url: Optional[str] = None
    page_fp: Optional[str] = None
    init_cookies: Optional[Dict[str, Any]] = None
    referer: Optional[str] = None
    abck_length_list: Optional[list] = None
    sbsd_js_url: Optional[str] = None
    diffcult: Optional[bool] = None
    os: Optional[str] = None
    engine: Optional[str] = None
    ua: Optional[str] = None
    region: Optional[str] = None
    request: Optional[Dict[str, Any]] = None
    includeResponseBody: Optional[bool] = None

    def __init__(self, url: str, proxy: Optional[str] = None,
                 akamai_js_url: Optional[str] = None, page_fp: Optional[str] = None,
                 init_cookies: Optional[Dict[str, Any]] = None,
                 referer: Optional[str] = None, abck_length_list: Optional[list] = None,
                 sbsd_js_url: Optional[str] = None, diffcult: Optional[bool] = None,
                 os: Optional[str] = None, engine: Optional[str] = None,
                 ua: Optional[str] = None, region: Optional[str] = None,
                 request: Optional[Dict[str, Any]] = None,
                 include_response_body: Optional[bool] = None):
        super().__init__('AkamaiTaskProxyLess')
        self.target_url = url
        self.proxy = proxy
        self.akamai_js_url = akamai_js_url
        self.page_fp = page_fp
        self.init_cookies = init_cookies
        self.referer = referer
        self.abck_length_list = abck_length_list
        self.sbsd_js_url = sbsd_js_url
        self.diffcult = diffcult
        self.os = os
        self.engine = engine
        self.ua = ua
        self.region = region
        self.request = request
        self.includeResponseBody = include_response_body


@dataclass
class KasadaCDTask(BaseTask):
    ct: str
    st: int
    site: str
    fc: Optional[str] = None
    os: Optional[str] = None
    engine: Optional[str] = None
    ua: Optional[str] = None
    region: Optional[str] = None

    def __init__(self, ct: str, st: int, site: str, fc: Optional[str] = None,
                 os: Optional[str] = None, engine: Optional[str] = None,
                 ua: Optional[str] = None, region: Optional[str] = None):
        super().__init__('KasadaCDTask')
        self.ct = ct
        self.st = st
        self.site = site
        self.fc = fc
        self.os = os
        self.engine = engine
        self.ua = ua
        self.region = region


@dataclass
class KasadaCTTaskProxyLess(BaseTask):
    target_url: str
    proxy: Optional[str] = None
    protected_api_domain: Optional[str] = None
    kasada_js_domain: Optional[str] = None
    init_cookies: Optional[Dict[str, Any]] = None
    os: Optional[str] = None
    engine: Optional[str] = None
    ua: Optional[str] = None
    region: Optional[str] = None
    request: Optional[Dict[str, Any]] = None
    includeResponseBody: Optional[bool] = None

    def __init__(self, url: str, proxy: Optional[str] = None,
                 protected_api_domain: Optional[str] = None,
                 kasada_js_domain: Optional[str] = None,
                 init_cookies: Optional[Dict[str, Any]] = None,
                 os: Optional[str] = None, engine: Optional[str] = None,
                 ua: Optional[str] = None, region: Optional[str] = None,
                 request: Optional[Dict[str, Any]] = None,
                 include_response_body: Optional[bool] = None):
        super().__init__('KasadaCTTaskProxyLess')
        self.target_url = url
        self.proxy = proxy
        self.protected_api_domain = protected_api_domain
        self.kasada_js_domain = kasada_js_domain
        self.init_cookies = init_cookies
        self.os = os
        self.engine = engine
        self.ua = ua
        self.region = region
        self.request = request
        self.includeResponseBody = include_response_body


@dataclass
class DataDomeSliderTask(BaseTask):
    websiteURL: Optional[str] = None
    captchaUrl: Optional[str] = None
    userAgent: Optional[str] = None
    proxy: Optional[str] = None
    skipAssets: Optional[bool] = None

    def __init__(self, url: Optional[str] = None, captcha_url: Optional[str] = None,
                 user_agent: Optional[str] = None, proxy: Optional[str] = None,
                 skip_assets: Optional[bool] = None):
        super().__init__('DataDomeSliderTask')
        self.websiteURL = url
        self.captchaUrl = captcha_url
        self.userAgent = user_agent
        self.proxy = proxy
        self.skipAssets = skip_assets


@dataclass
class DataDomeInterstitialTask(BaseTask):
    websiteURL: Optional[str] = None
    captchaUrl: Optional[str] = None
    userAgent: Optional[str] = None
    proxy: Optional[str] = None
    skipAssets: Optional[bool] = None

    def __init__(self, url: Optional[str] = None, captcha_url: Optional[str] = None,
                 user_agent: Optional[str] = None, proxy: Optional[str] = None,
                 skip_assets: Optional[bool] = None):
        super().__init__('DataDomeInterstitialTask')
        self.websiteURL = url
        self.captchaUrl = captcha_url
        self.userAgent = user_agent
        self.proxy = proxy
        self.skipAssets = skip_assets


@dataclass
class DataDomeTaskProxyLess(BaseTask):
    websiteURL: str
    ddjsKey: str
    cid: Optional[str] = None
    proxy: Optional[str] = None
    profile: Optional[str] = None
    serverHash: Optional[str] = None
    bpc: Optional[int] = None
    overrides: Optional[Dict[str, Any]] = None

    def __init__(self, url: str, ddjs_key: str, cid: Optional[str] = None,
                 proxy: Optional[str] = None, profile: Optional[str] = None,
                 server_hash: Optional[str] = None, bpc: Optional[int] = None,
                 overrides: Optional[Dict[str, Any]] = None):
        super().__init__('DataDomeTaskProxyLess')
        self.websiteURL = url
        self.ddjsKey = ddjs_key
        self.cid = cid
        self.proxy = proxy
        self.profile = profile
        self.serverHash = server_hash
        self.bpc = bpc
        self.overrides = overrides


@dataclass
class ReCaptchaAndroidTaskProxyLess(BaseTask):
    appKey: str
    appPackageName: str
    appAction: str
    sdkVersion: Optional[str] = None
    sdkInt: Optional[str] = None
    proxy: Optional[str] = None

    def __init__(self, site_key: str, package_name: str, action: str,
                 sdk_version: Optional[str] = None, sdk_int: Optional[str] = None,
                 proxy: Optional[str] = None):
        super().__init__('ReCaptchaAndroidTaskProxyLess')
        self.appKey = site_key
        self.appPackageName = package_name
        self.appAction = action
        self.sdkVersion = sdk_version
        self.sdkInt = sdk_int
        self.proxy = proxy


@dataclass
class ReCaptchaV2TaskProxyLess(BaseTask):
    websiteURL: str
    websiteKey: str
    userAgent: Optional[str] = None
    proxy: Optional[str] = None
    model: Optional[str] = None

    def __init__(self, url: str, site_key: str, user_agent: Optional[str] = None,
                 proxy: Optional[str] = None, model: Optional[str] = None):
        super().__init__('ReCaptchaV2TaskProxyLess')
        self.websiteURL = url
        self.websiteKey = site_key
        self.userAgent = user_agent
        self.proxy = proxy
        self.model = model


@dataclass
class ReCaptchaV3TaskProxyLess(BaseTask):
    websiteURL: str
    websiteKey: str
    pageAction: Optional[str] = None
    engine: Optional[str] = None

    def __init__(self, url: str, site_key: str, action: Optional[str] = None,
                 engine: Optional[str] = None):
        super().__init__('ReCaptchaV3TaskProxyLess')
        self.websiteURL = url
        self.websiteKey = site_key
        self.pageAction = action
        self.engine = engine


@dataclass
class HCaptchaTaskProxyLess(BaseTask):
    websiteURL: str
    websiteKey: str

    def __init__(self, url: str, site_key: str):
        super().__init__('HCaptchaTaskProxyLess')
        self.websiteURL = url
        self.websiteKey = site_key


@dataclass
class TurnstileTaskProxyLess(BaseTask):
    websiteURL: str
    websiteKey: str
    action: Optional[str] = None
    cData: Optional[str] = None
    proxy: Optional[str] = None

    def __init__(self, url: str, site_key: str, action: Optional[str] = None,
                 cdata: Optional[str] = None, proxy: Optional[str] = None):
        super().__init__('TurnstileTaskProxyLess')
        self.websiteURL = url
        self.websiteKey = site_key
        self.action = action
        self.cData = cdata
        self.proxy = proxy


@dataclass
class FunCaptchaTaskProxyLess(BaseTask):
    websiteURL: str
    websitePublicKey: str

    def __init__(self, url: str, pub_key: str):
        super().__init__('FunCaptchaTaskProxyLess')
        self.websiteURL = url
        self.websitePublicKey = pub_key


@dataclass
class GeeTestTaskProxyLess(BaseTask):
    websiteURL: str
    gt: str
    challenge: str

    def __init__(self, url: str, gt: str, challenge: str):
        super().__init__('GeeTestTaskProxyLess')
        self.websiteURL = url
        self.gt = gt
        self.challenge = challenge


@dataclass
class GeeTestV4TaskProxyLess(BaseTask):
    websiteURL: str
    captchaId: str
    riskType: str
    voice: Optional[bool] = None
    proxy: Optional[str] = None

    def __init__(self, url: str, captcha_id: str, risk_type: str = 'slide',
                 voice: Optional[bool] = None, proxy: Optional[str] = None):
        super().__init__('GeeTestV4TaskProxyLess')
        self.websiteURL = url
        self.captchaId = captcha_id
        self.riskType = risk_type
        self.voice = voice
        self.proxy = proxy


@dataclass
class AmazonWafTaskProxyLess(BaseTask):
    websiteURL: str
    websiteKey: str
    proxy: Optional[str] = None

    def __init__(self, url: str, site_key: str, proxy: Optional[str] = None):
        super().__init__('AmazonWafTaskProxyLess')
        self.websiteURL = url
        self.websiteKey = site_key
        self.proxy = proxy


@dataclass
class TencentSliderTaskProxyLess(BaseTask):
    websiteURL: str
    appid: str
    proxy: Optional[str] = None

    def __init__(self, url: str, appid: str, proxy: Optional[str] = None):
        super().__init__('TencentSliderTaskProxyLess')
        self.websiteURL = url
        self.appid = appid
        self.proxy = proxy


@dataclass
class FriendlyCaptchaV1TaskProxyLess(BaseTask):
    websiteURL: str
    websiteKey: str
    endpoint: Optional[str] = None
    puzzleEndpoint: Optional[str] = None

    def __init__(self, url: str, site_key: str, endpoint: Optional[str] = None,
                 puzzle_endpoint: Optional[str] = None):
        super().__init__('FriendlyCaptchaV1TaskProxyLess')
        self.websiteURL = url
        self.websiteKey = site_key
        self.endpoint = endpoint
        self.puzzleEndpoint = puzzle_endpoint


@dataclass
class FriendlyCaptchaTaskProxyLess(BaseTask):
    websiteURL: str
    websiteKey: str
    endpoint: Optional[str] = None
    userAgent: Optional[str] = None
    language: Optional[str] = None
    sdkUrl: Optional[str] = None

    def __init__(self, url: str, site_key: str, endpoint: Optional[str] = None,
                 user_agent: Optional[str] = None, language: Optional[str] = None,
                 sdk_url: Optional[str] = None):
        super().__init__('FriendlyCaptchaTaskProxyLess')
        self.websiteURL = url
        self.websiteKey = site_key
        self.endpoint = endpoint
        self.userAgent = user_agent
        self.language = language
        self.sdkUrl = sdk_url


@dataclass
class CloudflareJsdTaskProxyLess(BaseTask):
    websiteURL: str
    proxy: Optional[str] = None

    def __init__(self, url: str, proxy: Optional[str] = None):
        super().__init__('CloudflareJsdTaskProxyLess')
        self.websiteURL = url
        self.proxy = proxy


class TaskFactory:
    @staticmethod
    def serialize(task: BaseTask) -> dict:
        if not isinstance(task, BaseTask):
            raise TypeError('Task must inherit BaseTask')
        return task.to_dict()
