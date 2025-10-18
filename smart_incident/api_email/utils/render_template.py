from string import Template


def render_template(body, context):
    template = Template(body.replace("{{", "${").replace("}}", "}"))
    return template.safe_substitute(context)
