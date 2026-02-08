# from aiogram import Router
#
# # from . import admin_courses
# from . import start
#
#
# def include_routers():
#     main_router = Router()
#     main_router.include_router(start.router)
#     # main_router.include_router(admin_courses.router)
#
#     return main_router


from .start import router as start_router
from .order import router as order_router

def include_routers():
    from aiogram import Router
    main_router = Router()
    main_router.include_router(start_router)
    main_router.include_router(order_router)
    return main_router
