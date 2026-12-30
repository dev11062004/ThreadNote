# Detail


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**id** | **int** |  | 
**title** | **str** |  | 
**tags** | **List[str]** |  | 
**created_at** | **str** |  | 
**content** | **str** |  | 
**linked_notes** | [**List[NoteRef]**](NoteRef.md) |  | 
**backlinks** | [**List[NoteRef]**](NoteRef.md) |  | 
**unresolved_titles** | **List[str]** |  | 

## Example

```python
from knowledge_sdk.models.detail import Detail

# TODO update the JSON string below
json = "{}"
# create an instance of Detail from a JSON string
detail_instance = Detail.from_json(json)
# print the JSON string representation of the object
print(Detail.to_json())

# convert the object into a dict
detail_dict = detail_instance.to_dict()
# create an instance of Detail from a dict
detail_from_dict = Detail.from_dict(detail_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


