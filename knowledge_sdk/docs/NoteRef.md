# NoteRef


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**id** | **int** |  | 
**title** | **str** |  | 

## Example

```python
from knowledge_sdk.models.note_ref import NoteRef

# TODO update the JSON string below
json = "{}"
# create an instance of NoteRef from a JSON string
note_ref_instance = NoteRef.from_json(json)
# print the JSON string representation of the object
print(NoteRef.to_json())

# convert the object into a dict
note_ref_dict = note_ref_instance.to_dict()
# create an instance of NoteRef from a dict
note_ref_from_dict = NoteRef.from_dict(note_ref_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


