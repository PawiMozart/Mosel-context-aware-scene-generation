Mosel Currently Contains:
---
Loader of Jsons into ComfyUI
Converter that takes data and converts to text for preview
Converter that takes data and coverts to image for preview
Editor that takes data and puts it to a UI for editable nodes for modification

Author Notes
---

The architecture docs are out of date, i have chosen to leave them as current notes because some info in them is still relevant to mosel. this doc however takes top priority for development focus

The first milestone is to build a working retrieval based system
it will work as follows;
A custom ComfyUI node will load the llm, it will have two inputs, a prompt (contains the descriptive language prompt), a load of the mosel pose library,
this will allow the loaded llm to read each files metadata and decide which pose for the mosel python interface to pull.
it will have one output, text commands that will be connected to mosel python interface

mosel python interface will run the given commands by the llm. the command given is a pull request from the library to give the desired pose that the llm has decided is best. this pose will then go into an adaptor for open pose

Json Format
---
Below is an example of a json format
```
{
    "schema_version": "1.0",
    "metadata": {
        "id": "mosel_core:human_standing_neutral",
        "name": "Standing Neutral",
        "description": "Baseline standing configuration using the default Mosel Human skeleton coordinates.",
        "category": "standing",
        "tags": [
            "standing",
            "neutral",
            "baseline"
        ],
        "aliases": [
            "default standing",
            "idle"
        ]
    },
    "skeleton": {
        "id": "human",
        "version": "1.0"
    },
    "landmarks": [
        {
            "landmark": "head",
            "position": {
                "x": -0.0015806081354360056,
                "y": 0.761949738017089,
                "z": 0
            },
            "position_state": "KNOWN",
            "visibility_state": "SHOWN"
        },
        {
            "landmark": "neck",
            "position": {
                "x": -0.010026326420307168,
                "y": 0.5256438309875405,
                "z": 0
            },
            "position_state": "KNOWN",
            "visibility_state": "SHOWN"
        },
        {
            "landmark": "sternum",
            "position": {
                "x": 0,
                "y": 0.3,
                "z": 0
            },
            "position_state": "KNOWN",
            "visibility_state": "SHOWN"
        },
        {
            "landmark": "spine",
            "position": {
                "x": 0,
                "y": 0,
                "z": 0
            },
            "position_state": "KNOWN",
            "visibility_state": "SHOWN"
        },
        {
            "landmark": "tailbone",
            "position": {
                "x": 0,
                "y": -0.3,
                "z": 0
            },
            "position_state": "KNOWN",
            "visibility_state": "SHOWN"
        },
        {
            "landmark": "left_shoulder",
            "position": {
                "x": 0.3,
                "y": 0.45,
                "z": 0
            },
            "position_state": "KNOWN",
            "visibility_state": "SHOWN"
        },
        {
            "landmark": "right_shoulder",
            "position": {
                "x": -0.3,
                "y": 0.45,
                "z": 0
            },
            "position_state": "KNOWN",
            "visibility_state": "SHOWN"
        },
        {
            "landmark": "left_elbow",
            "position": {
                "x": 0.5136082072416966,
                "y": 0.20494295716172461,
                "z": 0
            },
            "position_state": "KNOWN",
            "visibility_state": "SHOWN"
        },
        {
            "landmark": "right_elbow",
            "position": {
                "x": -0.5547751557944886,
                "y": 0.20494295716172461,
                "z": 0
            },
            "position_state": "KNOWN",
            "visibility_state": "SHOWN"
        },
        {
            "landmark": "left_wrist",
            "position": {
                "x": 0.8,
                "y": -0.1,
                "z": 0
            },
            "position_state": "KNOWN",
            "visibility_state": "SHOWN"
        },
        {
            "landmark": "right_wrist",
            "position": {
                "x": -0.8,
                "y": -0.1,
                "z": 0
            },
            "position_state": "KNOWN",
            "visibility_state": "SHOWN"
        },
        {
            "landmark": "left_hip",
            "position": {
                "x": 0.2,
                "y": -0.2,
                "z": 0
            },
            "position_state": "KNOWN",
            "visibility_state": "SHOWN"
        },
        {
            "landmark": "right_hip",
            "position": {
                "x": -0.2,
                "y": -0.2,
                "z": 0
            },
            "position_state": "KNOWN",
            "visibility_state": "SHOWN"
        },
        {
            "landmark": "left_knee",
            "position": {
                "x": 0.29401953183505,
                "y": -0.6136882207620686,
                "z": 0
            },
            "position_state": "KNOWN",
            "visibility_state": "SHOWN"
        },
        {
            "landmark": "right_knee",
            "position": {
                "x": -0.29295788896348657,
                "y": -0.6558857041602023,
                "z": 0
            },
            "position_state": "KNOWN",
            "visibility_state": "SHOWN"
        },
        {
            "landmark": "left_ankle",
            "position": {
                "x": 0.40381386953837334,
                "y": -1.2424307233942602,
                "z": 0
            },
            "position_state": "KNOWN",
            "visibility_state": "SHOWN"
        },
        {
            "landmark": "right_ankle",
            "position": {
                "x": -0.3985293675243745,
                "y": -1.2593097167535139,
                "z": 0
            },
            "position_state": "KNOWN",
            "visibility_state": "SHOWN"
        }
    ],
    "orientation": {
        "facing_direction": "FRONT",
        "head_orientation": "FRONT",
        "head_pitch": 0
    }
}
'''
```
Milestone 2
---

