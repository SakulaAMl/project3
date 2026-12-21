from .profile import PROFILE


def site_profile(request):
    """让所有模板（包括登录页）都能直接使用 profile。"""
    return {"profile": PROFILE}