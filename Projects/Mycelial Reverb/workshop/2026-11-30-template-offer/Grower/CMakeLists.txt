# The build is all in the shared machinery (machinery/plugin.cmake). This file
# only finds it: the nearest folder above this one that holds machinery/.
cmake_minimum_required(VERSION 3.22)
project(VSTTemplatePlugin)

set(_up "${CMAKE_CURRENT_SOURCE_DIR}")
while(NOT EXISTS "${_up}/machinery/plugin.cmake")
    get_filename_component(_parent "${_up}" DIRECTORY)
    if(_parent STREQUAL _up)
        message(FATAL_ERROR "no machinery/plugin.cmake above ${CMAKE_CURRENT_SOURCE_DIR}")
    endif()
    set(_up "${_parent}")
endwhile()
include("${_up}/machinery/plugin.cmake")

# The offer's own check, beside the template's three targets.
juce_add_console_app(GrowerStateCheck VERSION 0.0.1)
target_sources(GrowerStateCheck PRIVATE "${PLUGIN_DIR}/statecheck.cpp" "${MACHINERY_DIR}/src/PluginProcessor.cpp")
target_include_directories(GrowerStateCheck PRIVATE ${INCLUDES})
target_compile_definitions(GrowerStateCheck PUBLIC ${COMMON_DEFS} JUCE_WEB_BROWSER=0)
target_link_libraries(GrowerStateCheck PRIVATE juce::juce_audio_utils PUBLIC juce::juce_recommended_config_flags)
