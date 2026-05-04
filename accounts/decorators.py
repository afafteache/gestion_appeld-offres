from functools import wraps
from django.core.exceptions import PermissionDenied
from django.shortcuts import redirect

def role_requis(*roles):
    def decorator(view_func):
        @wraps(view_func)
        def wrapper(request, *args, **kwargs):
            if not request.user.is_authenticated:
                return redirect('accounts:login')
            try:
                try:
                    profil = request.user.profil
                except AttributeError:
                    profil = request.user.profile

                role = profil.role
                print(f"DEBUG → user: {request.user.username} | role: '{role}' | roles requis: {roles}")

                if role not in roles:
                    raise PermissionDenied

            except PermissionDenied:
                raise
            except Exception as e:
                print(f"DEBUG → ERREUR profil introuvable : {e}")
                raise PermissionDenied

            return view_func(request, *args, **kwargs)
        return wrapper
    return decorator


# Alias pratiques utilisés dans les vues
def admin_required(view_func):
    return role_requis('admin')(view_func)

def directeur_required(view_func):
    return role_requis('admin', 'directeur')(view_func)

def fonctionnaire_required(view_func):
    return role_requis('admin', 'directeur', 'fonctionnaire')(view_func)