init python:

    layout.provides('navigation')

    # The ground image.
    config.navigation_ground = None

    # The idle image.
    config.navigation_idle = None

    # The hover image.
    config.navigation_hover = None

    # The selected idle image.
    config.navigation_selected_idle = None

    # The selected hover image.
    config.navigation_selected_hover = None

    # The hotspots. Each hotspot is defined by a tuple giving:
    # - The x-coordinate of the left side.
    # - The y-coordinate of the top side.
    # - The x-coordinate of the right side.
    # - The y-coordinate of the bottoms side.
    # - The name of the game menu button this is equivalent to.
    config.navigation_hotspots = None

    def _navigation_items(screen):

        gm = dict()

        for e in config.game_menu:
            screen_ = e[0]
            name_ = e[1]
            act = e[2]
            enable = e[3]

            gm[name_] = (screen_, act, enable)

        items = [ ]

        for (x0, y0, x1, y1, name) in config.navigation_hotspots:

            if name not in gm:
                raise Exception("%r was used in a game menu hotspot, but isn't the name of a game menu button." % name)

            screen_, act, enable = gm[name]

            if not eval(enable):
                continue

            if screen_ == screen:
                idle = config.navigation_selected_idle
                hover = config.navigation_selected_hover
            else:
                idle = config.navigation_idle
                hover = config.navigation_hover

            items.append({
                "idle": Crop((x0, y0, x1 - x0, y1 - y0), idle),
                "hover": Crop((x0, y0, x1 - x0, y1 - y0), hover),
                "x": x0,
                "y": y0,
                "action": act,
                })

        return items

    def _navigation(screen=None):
        items = [ ] if screen is None else _navigation_items(screen)
        renpy.use_screen("_imagemap_navigation", screen, items)

    layout.navigation = _navigation

screen _imagemap_navigation(screen, items):

    window:
        style style.gm_root[screen]

        fixed:
            null

            if screen is not None:
                fixed:
                    style "imagemap"

                    add config.navigation_ground

                    for item in items:
                        imagebutton:
                            idle item["idle"]
                            hover item["hover"]
                            action item["action"]
                            style "imagemap_button"
                            xpos item["x"]
                            ypos item["y"]
                            xanchor 0
                            yanchor 0
                            focus_mask True
