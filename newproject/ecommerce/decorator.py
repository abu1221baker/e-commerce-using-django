from django.shortcuts import redirect

def restriction(allowed_roles=[]):
    def decorator(view_fuction):
        def wrapper(request,*args, **kwargs):
            
            user_group = request.user.groups.all()

            for group in user_group:
                if group.name in allowed_roles:
                    return view_fuction(request,*args, **kwargs)
            else:
                return redirect("error_page")
        return wrapper
    return decorator

def unauthenticacted_user(view_function):
    def wrapper(request,*args, **kwargs):
        if request.user.is_authenticated:
            return redirect("home")
        else:
            return view_function(request,*args, **kwargs)
    return wrapper