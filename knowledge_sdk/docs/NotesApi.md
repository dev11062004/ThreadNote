# knowledge_sdk.NotesApi

All URIs are relative to *http://127.0.0.1:8000*

Method | HTTP request | Description
------------- | ------------- | -------------
[**create_note**](NotesApi.md#create_note) | **POST** /notes/ | Create Note
[**get_note**](NotesApi.md#get_note) | **GET** /notes/{note_id} | Get Note
[**link_notes**](NotesApi.md#link_notes) | **PATCH** /notes/{note_id}/link | Link Notes
[**list_notes**](NotesApi.md#list_notes) | **GET** /notes/ | List Notes
[**suggest_tags**](NotesApi.md#suggest_tags) | **GET** /tags/ | Suggest Tags


# **create_note**
> Detail create_note(new_note)

Create Note

### Example


```python
import knowledge_sdk
from knowledge_sdk.models.detail import Detail
from knowledge_sdk.models.new_note import NewNote
from knowledge_sdk.rest import ApiException
from pprint import pprint

# Defining the host is optional and defaults to http://127.0.0.1:8000
# See configuration.py for a list of all supported configuration parameters.
configuration = knowledge_sdk.Configuration(
    host = "http://127.0.0.1:8000"
)


# Enter a context with an instance of the API client
with knowledge_sdk.ApiClient(configuration) as api_client:
    # Create an instance of the API class
    api_instance = knowledge_sdk.NotesApi(api_client)
    new_note = knowledge_sdk.NewNote() # NewNote | 

    try:
        # Create Note
        api_response = api_instance.create_note(new_note)
        print("The response of NotesApi->create_note:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling NotesApi->create_note: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **new_note** | [**NewNote**](NewNote.md)|  | 

### Return type

[**Detail**](Detail.md)

### Authorization

No authorization required

### HTTP request headers

 - **Content-Type**: application/json
 - **Accept**: application/json

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**201** | Successful Response |  -  |
**422** | Validation Error |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **get_note**
> Detail get_note(note_id)

Get Note

### Example


```python
import knowledge_sdk
from knowledge_sdk.models.detail import Detail
from knowledge_sdk.rest import ApiException
from pprint import pprint

# Defining the host is optional and defaults to http://127.0.0.1:8000
# See configuration.py for a list of all supported configuration parameters.
configuration = knowledge_sdk.Configuration(
    host = "http://127.0.0.1:8000"
)


# Enter a context with an instance of the API client
with knowledge_sdk.ApiClient(configuration) as api_client:
    # Create an instance of the API class
    api_instance = knowledge_sdk.NotesApi(api_client)
    note_id = 56 # int | 

    try:
        # Get Note
        api_response = api_instance.get_note(note_id)
        print("The response of NotesApi->get_note:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling NotesApi->get_note: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **note_id** | **int**|  | 

### Return type

[**Detail**](Detail.md)

### Authorization

No authorization required

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: application/json

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | Successful Response |  -  |
**422** | Validation Error |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **link_notes**
> Detail link_notes(note_id, new_link)

Link Notes

### Example


```python
import knowledge_sdk
from knowledge_sdk.models.detail import Detail
from knowledge_sdk.models.new_link import NewLink
from knowledge_sdk.rest import ApiException
from pprint import pprint

# Defining the host is optional and defaults to http://127.0.0.1:8000
# See configuration.py for a list of all supported configuration parameters.
configuration = knowledge_sdk.Configuration(
    host = "http://127.0.0.1:8000"
)


# Enter a context with an instance of the API client
with knowledge_sdk.ApiClient(configuration) as api_client:
    # Create an instance of the API class
    api_instance = knowledge_sdk.NotesApi(api_client)
    note_id = 56 # int | 
    new_link = knowledge_sdk.NewLink() # NewLink | 

    try:
        # Link Notes
        api_response = api_instance.link_notes(note_id, new_link)
        print("The response of NotesApi->link_notes:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling NotesApi->link_notes: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **note_id** | **int**|  | 
 **new_link** | [**NewLink**](NewLink.md)|  | 

### Return type

[**Detail**](Detail.md)

### Authorization

No authorization required

### HTTP request headers

 - **Content-Type**: application/json
 - **Accept**: application/json

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | Successful Response |  -  |
**422** | Validation Error |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **list_notes**
> List[Note] list_notes(tag=tag, keyword=keyword)

List Notes

### Example


```python
import knowledge_sdk
from knowledge_sdk.models.note import Note
from knowledge_sdk.rest import ApiException
from pprint import pprint

# Defining the host is optional and defaults to http://127.0.0.1:8000
# See configuration.py for a list of all supported configuration parameters.
configuration = knowledge_sdk.Configuration(
    host = "http://127.0.0.1:8000"
)


# Enter a context with an instance of the API client
with knowledge_sdk.ApiClient(configuration) as api_client:
    # Create an instance of the API class
    api_instance = knowledge_sdk.NotesApi(api_client)
    tag = '' # str |  (optional) (default to '')
    keyword = '' # str |  (optional) (default to '')

    try:
        # List Notes
        api_response = api_instance.list_notes(tag=tag, keyword=keyword)
        print("The response of NotesApi->list_notes:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling NotesApi->list_notes: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **tag** | **str**|  | [optional] [default to &#39;&#39;]
 **keyword** | **str**|  | [optional] [default to &#39;&#39;]

### Return type

[**List[Note]**](Note.md)

### Authorization

No authorization required

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: application/json

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | Successful Response |  -  |
**422** | Validation Error |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **suggest_tags**
> List[str] suggest_tags(prefix=prefix, limit=limit)

Suggest Tags

### Example


```python
import knowledge_sdk
from knowledge_sdk.rest import ApiException
from pprint import pprint

# Defining the host is optional and defaults to http://127.0.0.1:8000
# See configuration.py for a list of all supported configuration parameters.
configuration = knowledge_sdk.Configuration(
    host = "http://127.0.0.1:8000"
)


# Enter a context with an instance of the API client
with knowledge_sdk.ApiClient(configuration) as api_client:
    # Create an instance of the API class
    api_instance = knowledge_sdk.NotesApi(api_client)
    prefix = '' # str |  (optional) (default to '')
    limit = 50 # int |  (optional) (default to 50)

    try:
        # Suggest Tags
        api_response = api_instance.suggest_tags(prefix=prefix, limit=limit)
        print("The response of NotesApi->suggest_tags:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling NotesApi->suggest_tags: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **prefix** | **str**|  | [optional] [default to &#39;&#39;]
 **limit** | **int**|  | [optional] [default to 50]

### Return type

**List[str]**

### Authorization

No authorization required

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: application/json

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | Successful Response |  -  |
**422** | Validation Error |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

