import os
import configparser

class ComponentParser:
    def __init__(self, settings_dir):
        self.settings_dir = settings_dir
        self.base_dir = os.path.join(settings_dir, 'Torch', 'layer_component')
        self.components = {}
        self.categories = []

    def parse(self):
        # 1. Read layer_component.txt for categories
        main_file = os.path.join(self.base_dir, 'layer_component.txt')
        if not os.path.exists(main_file):
            return {"error": "Main component file not found"}

        config = configparser.ConfigParser(allow_no_value=True)
        config.optionxform = str # Preserve case
        # ConfigParser requires section headers. sdcproj has them, but let's check layer_component.txt structure.
        # It has [Category], [IO], etc.
        config.read(main_file)

        # Get Categories
        if 'Category' in config:
            self.categories = list(config['Category'].keys())

        result = []

        for cat in self.categories:
            cat_obj = {'name': cat, 'components': []}
            if cat in config:
                # List of components in this category
                comp_names = list(config[cat].keys())
                for comp_name in comp_names:
                    comp_data = self.parse_component(cat, comp_name)
                    if comp_data:
                        cat_obj['components'].append(comp_data)
            result.append(cat_obj)

        return result

    def parse_component(self, category, name):
        # File is at base_dir/Category/Name.txt
        # Special handling for "Arithmetic (N Inputs)" which was renamed
        path = os.path.join(self.base_dir, category, f"{name}.txt")
        if not os.path.exists(path):
             return None

        # Parse individual component file
        # Format is slightly custom INI.
        # [Property] list properties
        # [Property_PropName] details

        try:
            c = configparser.ConfigParser(allow_no_value=True)
            c.optionxform = str # Preserve case
            c.read(path)

            props = []
            if 'Property' in c:
                prop_keys = list(c['Property'].keys())
                for pk in prop_keys:
                    p_section = f"Property_{pk}"
                    if p_section in c:
                        prop_def = dict(c[p_section])
                        prop_def['Name'] = pk
                        # Add options if Type=Option
                        if prop_def.get('type') == 'Option':
                            opt_sect = f"Property_{pk}_Option"
                            if opt_sect in c:
                                prop_def['Options'] = list(c[opt_sect].keys())
                        props.append(prop_def)

            return {
                'name': name,
                'category': category,
                'properties': props
            }
        except Exception as e:
            print(f"Error parsing {name}: {e}")
            return None
