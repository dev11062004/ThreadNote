# NewNote


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**title** | **str** |  | 
**content** | **str** |  | [optional] [default to '']
**tags** | **List[str]** |  | [optional] 

## Example

```python
from knowledge_sdk.models.new_note import NewNote

# TODO update the JSON string below
json = "{}"
# create an instance of NewNote from a JSON string
new_note_instance = NewNote.from_json(json)
# print the JSON string representation of the object
print(NewNote.to_json())

# convert the object into a dict
new_note_dict = new_note_instance.to_dict()
# create an instance of NewNote from a dict
new_note_from_dict = NewNote.from_dict(new_note_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


