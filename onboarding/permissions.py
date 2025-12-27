from rest_framework import permissions

class IsOnboardingNotSubmitted(permissions.BasePermission):
    """
    Permission class to block POST/PUT/PATCH/DELETE requests 
    if the user has already submitted their onboarding.
    """
    message = "Onboarding already submitted."

    def has_permission(self, request, view):
        if request.method in permissions.SAFE_METHODS:
            return True
        
        # Check if user has a profile and if it's submitted
        return not (hasattr(request.user, 'profile') and request.user.profile.onboarding_submitted)
