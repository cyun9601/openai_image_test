from typing import Dict

def omit_image_data_from_response_dict(response_dict:Dict) -> Dict:
    # data 부분 너무 길어서 렌더링이 안됨. 일부만 발췌하는걸로 수정
    _response = response_dict.copy()

    for _data_dict in _response['data']: 
        if "b64_json" in _data_dict: 
            _data_dict["b64_json"] = _data_dict["b64_json"][:10] + "..."
    return _response
