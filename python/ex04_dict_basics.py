# Define shader_params dictionary
shader_params = {"rim_power": 0, "outline_color": "#FFFFFF", "use_toon": True}

# Add a new entry and update an existing value
shader_params["shadow_threshold"] = 0.5
shader_params["outline_color"] = "#43FF0F"

# Print dictionary values and test safe lookup with .get()
print(shader_params)
print(shader_params["rim_power"])
print(shader_params.get("specular_color", "none"))
