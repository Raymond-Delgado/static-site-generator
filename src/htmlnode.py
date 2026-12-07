class HTMLNode:
  def __init__(
    self, 
    tag: str | None = None, 
    value: str | None = None, 
    children: list['HTMLNode'] | None = None, 
    props: dict[str, str] | None = None
    ):
    self.tag = tag
    self.value = value
    self.children = children
    self.props = props
  
  def to_html(self):
    pass
  
  def props_to_html(self):
    output = ''
    if self.props:
      for i, (k,v) in enumerate(self.props.items()):
        output = output + f' {k}="{self.props[k]}"'
    return output
  
  def __eq__(self, other):
    return(
      self.tag == other.tag
      and self.value == other.value
      and self.children == other.children
      and self.props == other.props 
    )
  def __repr__(self):
    return f'HTMLNode({self.tag}, {self.value}, {self.children}, {self.props})'

class LeafNode(HTMLNode):

  def __init__(
    self,
    tag: str | None,
    value: str | None,
    props: dict[str, str] | None = None
  ):
    super().__init__(tag = tag, value = value, props = props)
  
  def to_html(self):
    if self.value is None:
      raise ValueError('VALUE ERROR - Leaf Node must have a value.')
    if not self.tag:
      return self.value
    else:
      return f'<{self.tag}{self.props_to_html()}>{self.value}</{self.tag}>'
  
  def __eq__(self, other):
    return(
      self.tag == other.tag
      and self.value == other.value
      and self.props == other.props 
    )
  
  def __repr__(self):
    return f'LeafNode({self.tag}, {self.value}, {self.props})'

class ParentNode(HTMLNode):
  def __init__(
    self,
    tag: str | None,
    children: list['HTMLNode'] | None,
    props: dict[str, str] | None = None

  ):
    super().__init__(tag = tag, children = children, props = props)
  
  def to_html(self):
    if self.tag is None:
      raise ValueError('VALUE ERROR - HTML Tag is needed')
    if self.children is None:
      raise ValueError('VALUE ERROR - List of HTML Nodes are needed')
    output = ''
    for kid in self.children:
      output = output + kid.to_html()
    output = f'<{self.tag}{self.props_to_html()}>'+output+f'</{self.tag}>'
    return output