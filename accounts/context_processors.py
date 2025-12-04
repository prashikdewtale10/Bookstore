# This module used to inject profile initials into template globally.
def user_profile(request):
    if request.user.is_authenticated:
        return {"profile": request.user.profile}
    return {}
