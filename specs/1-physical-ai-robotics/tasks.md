# Tasks: AI/Spec-Driven Book on Physical AI & Humanoid Robotics

**Input**: Design documents from `specs/1-physical-ai-robotics/`
**Prerequisites**: `plan.md`, `spec.md`, `research.md`, `data-model.md`, `contracts/README.md`, `quickstart.md`.

**Tests**: Test tasks are included where relevant to ensure reproducibility and validation of examples.

**Organization**: Tasks are grouped by user story and phase to enable independent implementation and testing of each story.

## Format: `[ID] [P?] [Story] Description`

-   **[P]**: Can run in parallel (different files, no dependencies)
-   **[Story]**: Which user story this task belongs to (e.g., US1, US2, US3)
-   Include exact file paths in descriptions

## Path Conventions

-   **Book content**: `book/docs/`
-   **Code examples**: `code-examples/`
-   **Hardware guides**: `hardware-guides/`

---

## Phase 1: Setup (Shared Infrastructure)

**Purpose**: Project initialization and basic Docusaurus structure, GitHub repository, and CI/CD setup.

- [X] T001 Create root project directory structure `book/`, `code-examples/`, `hardware-guides/`
- [X] T002 Initialize Docusaurus project within `book/` directory `book/package.json`, `book/docusaurus.config.js`
-   [ ] T003 [P] Configure Docusaurus sidebar with initial section structure `book/sidebar.js`
- [X] T004 Initialize Git repository and first commit `.`
- [X] T005 [P] Setup GitHub Actions workflow for Docusaurus build and deploy to GitHub Pages `.github/workflows/deploy.yml`
- [X] T006 [P] Add initial `README.md` to root directory `README.md`
- [X] T007 Create `book/docs/introduction.md` for project introduction content `book/docs/introduction.md`

---

## Phase 2: Foundational (Blocking Prerequisites)

**Purpose**: Core infrastructure and environment setup required before any user story content or code can be developed.

- [X] T008 Document initial Docusaurus configuration and usage `book/docs/configuration.md`

- [X] T009 [P] Document basic ROS 2 Humble setup and verification in `book/docs/ros2/setup.md`

- [X] T010 [P] Validate ROS 2 Humble installation and environment on Ubuntu 22.04 `code-examples/ros2-setup/check_ros2_humble.py`

- [X] T011 [P] Document initial Gazebo and NVIDIA Isaac Sim setup `book/docs/digital-twin/setup-sims.md`

- [X] T012 [P] Validate basic Gazebo and Isaac Sim installation `code-examples/simulation-setup/check_sims.py`

---

## Phase 3: User Story 1 - Building the Robotic Nervous System with ROS 2 (Priority: P1) 🎯 MVP

**Goal**: Readers will learn to set up and program ROS 2 nodes in Python.

**Independent Test**: Readers can successfully create, compile, and execute basic ROS 2 publisher/subscriber nodes in Python, demonstrating inter-node communication.

- [X] T013 [US1] Author "ROS 2 Basics: Nodes, Topics, Services" chapter `book/docs/ros2/basics.md`

- [X] T014 [P] [US1] Develop ROS 2 Python talker node example `code-examples/ros2-nodes/simple_talker.py`

- [X] T015 [P] [US1] Develop ROS 2 Python listener node example `code-examples/ros2-nodes/simple_listener.py`

- [X] T016 [US1] Author "Creating Custom ROS 2 Messages" chapter `book/docs/ros2/custom_messages.md`

- [X] T017 [P] [US1] Develop custom ROS 2 message definition `code-examples/ros2-nodes/msg/CustomMsg.msg`

- [X] T018 [US1] Integrate ROS 2 examples into Docusaurus `book/docs/ros2/basics.md`

- [X] T019 [P] [US1] Validate ROS 2 talker-listener example functionality `code-examples/ros2-nodes/test_talker_listener.py`

---

## Phase 4: User Story 2 - Simulating Humanoid Robots with Digital Twins (Priority: P1)

**Goal**: Readers will utilize Gazebo, Unity, and NVIDIA Isaac Sim to create and interact with digital twin simulations.

**Independent Test**: Readers can launch a simulated humanoid robot in at least two different environments (e.g., Gazebo and Isaac Sim) and teleoperate it.

- [X] T020 [US2] Author "Introduction to Digital Twins & Simulators" chapter `book/docs/digital-twin/introduction.md`

- [X] T021 [US2] Author "Humanoid Robot Models & URDF" chapter `book/docs/digital-twin/humanoid_models.md`

- [X] T022 [P] [US2] Develop basic Gazebo humanoid robot spawn and control example `code-examples/simulation-scripts/gazebo_humanoid_teleop.py`

- [X] T023 [P] [US2] Develop basic Isaac Sim humanoid robot spawn and control example `code-examples/simulation-scripts/isaac_humanoid_teleop.py`

- [X] T024 [US2] Author "Integrating ROS 2 with Simulators" chapter `book/docs/digital-twin/ros2_integration.md`

- [X] T025 [US2] Integrate simulator examples into Docusaurus `book/docs/digital-twin/`

- [X] T026 [P] [US2] Validate Gazebo humanoid teleop functionality `code-examples/simulation-scripts/test_gazebo_teleop.py`

- [X] T027 [P] [US2] Validate Isaac Sim humanoid teleop functionality `code-examples/simulation-scripts/test_isaac_teleop.py`

---

## Phase 5: User Story 3 - Deploying Edge Perception with NVIDIA Jetson (Priority: P2)

**Goal**: Readers will deploy computer vision and perception algorithms onto NVIDIA Jetson Edge AI devices.

**Independent Test**: Readers can deploy a pre-trained object detection model to an NVIDIA Jetson device and process a live camera feed.

- [X] T028 [US3] Author "Introduction to Edge AI & NVIDIA Jetson" chapter `book/docs/ai-brain/jetson_intro.md`

- [X] T029 [US3] Author "Deploying Perception Models on Jetson" chapter `book/docs/ai-brain/jetson_perception.md`

- [X] T030 [P] [US3] Develop Jetson object detection example (using onboard camera) `code-examples/jetson-perception/object_detection.py`

- [X] T031 [P] [US3] Prepare required pre-trained models for Jetson deployment `code-examples/jetson-perception/models/`

- [X] T032 [US3] Integrate Jetson examples into Docusaurus `book/docs/ai-brain/`

- [X] T033 [P] [US3] Validate Jetson object detection on a live feed `code-examples/jetson-perception/test_object_detection.py`

---

## Phase 6: User Story 4 - Conversational Humanoid Robotics with LLMs and Whisper (Priority: P2)

**Goal**: Readers will integrate voice command processing using OpenAI Whisper and LLMs for cognitive planning.

**Independent Test**: Readers can speak a command, have it transcribed by Whisper, and use an LLM to generate a robotic action plan.

- [X] T034 [US4] Author "Speech Recognition with OpenAI Whisper" chapter `book/docs/conversational-robotics/whisper.md`

- [X] T035 [US4] Author "LLMs for Robotic Planning" chapter `book/docs/conversational-robotics/llm_planning.md`

- [X] T036 [P] [US4] Develop Whisper speech-to-text integration example `code-examples/vla-llm-whisper/speech_to_text.py`

- [X] T037 [P] [US4] Develop LLM-based action planner example (ROS 2 interface) `code-examples/vla-llm-whisper/llm_action_planner.py`

- [X] T038 [US4] Integrate conversational robotics examples into Docusaurus `book/docs/conversational-robotics/`

- [X] T039 [P] [US4] Validate Whisper transcription accuracy `code-examples/vla-llm-whisper/test_whisper_accuracy.py`

- [X] T040 [P] [US4] Validate LLM action plan generation from text `code-examples/vla-llm-whisper/test_llm_planner.py`

---

## Phase 7: User Story 5 - Designing Physical AI Lab Architectures (Priority: P3)

**Goal**: Readers will analyze and design various physical AI lab architectures.

**Independent Test**: Readers can evaluate a given set of project requirements and propose a suitable lab architecture (On-Prem, Cloud, or Hybrid) with justification.

- [X] T041 [US5] Author "Lab Architecture: On-Premise vs Cloud" chapter `book/docs/lab-architecture/cloud_vs_onprem.md`

- [X] T042 [US5] Author "Hardware Planning & Budgeting" chapter `book/docs/lab-architecture/hardware_planning.md`

- [X] T043 [US5] Develop example lab architecture diagrams (Mermaid/Excalidraw) `hardware-guides/lab_architectures.md`

- [X] T044 [US5] Integrate lab architecture content into Docusaurus `book/docs/lab-architecture/`

- [X] T045 [P] [US5] Validate lab architecture recommendations against example scenarios `hardware-guides/test_lab_scenarios.md`

---

## Phase 8: User Story 6 - Capstone: Autonomous Humanoid Robot Pipeline (Priority: P1)

**Goal**: Readers will integrate all learned modules into a complete Capstone project.

**Independent Test**: Readers can issue a voice command to a simulated humanoid robot, observe it perceiving an object, navigating to it, and performing a manipulation task.

- [X] T046 [US6] Author "Capstone Project: End-to-End Humanoid Control" chapter `book/docs/capstone/overview.md`

- [X] T047 [US6] Author "Integrating VLA with ROS 2 Navigation & Manipulation" chapter `book/docs/capstone/vla_integration.md`

- [X] T048 [P] [US6] Develop Capstone voice command interface `code-examples/capstone-pipeline/voice_command_interface.py`

- [X] T049 [P] [US6] Develop Capstone perception module (ROS 2 node) `code-examples/capstone-pipeline/perception_node.py`

- [X] T050 [P] [US6] Develop Capstone navigation integration (ROS 2 Nav2) `code-examples/capstone-pipeline/navigation_integration.py`

- [X] T051 [P] [US6] Develop Capstone manipulation module (ROS 2 node) `code-examples/capstone-pipeline/manipulation_node.py`

- [X] T052 [US6] Integrate Capstone project into Docusaurus `book/docs/capstone/`

- [X] T053 [P] [US6] Validate Capstone pipeline end-to-end in simulation `code-examples/capstone-pipeline/test_end_to_end.py`

---

## Phase 9: Polish & Cross-Cutting Concerns

**Purpose**: Improvements that affect multiple user stories, final review, and deployment preparation.

- [X] T054 [P] Final review and editing of all book chapters `book/docs/`

- [X] T055 [P] Review and refactor all code examples for consistency and best practices `code-examples/`

- [X] T056 [P] Ensure all diagrams match implemented pipelines `book/docs/`

- [X] T057 Run Docusaurus build validation `book/`

- [X] T058 Run quickstart.md validation `quickstart.md`

- [X] T059 Final GitHub Pages deployment test `.`

- [X] T060 Author "Troubleshooting & Debugging" guide `book/docs/troubleshooting.md`

- [X] T061 Author "Final Validation Checklist" for readers `book/docs/validation.md`

---

## Dependencies & Execution Order

### Phase Dependencies

-   **Setup (Phase 1)**: No dependencies - can start immediately.
-   **Foundational (Phase 2)**: Depends on Setup completion - BLOCKS all user stories.
-   **User Stories (Phase 3-8)**: All depend on Foundational phase completion.
    *   User stories can then proceed in parallel (if staffed).
    *   Recommended sequential execution by priority: US1 (P1), US2 (P1), US6 (P1), US3 (P2), US4 (P2), US5 (P3).
-   **Polish (Phase 9)**: Depends on all user stories being complete.

### User Story Dependencies

-   **User Story 1 (P1)**: Can start after Foundational (Phase 2). No dependencies on other stories.
-   **User Story 2 (P1)**: Can start after Foundational (Phase 2). No dependencies on other stories.
-   **User Story 3 (P2)**: Can start after Foundational (Phase 2). Depends on US1 (ROS 2 basics).
-   **User Story 4 (P2)**: Can start after Foundational (Phase 2). Depends on US1 (ROS 2 basics).
-   **User Story 5 (P3)**: Can start after Foundational (Phase 2). Independent of other user stories for core content, but benefits from understanding of all system components.
-   **User Story 6 (P1)**: Can start after Foundational (Phase 2). Depends on US1, US2, US3, US4 (integrates all prior modules).

### Within Each User Story

*   Authoring content before developing code examples (iterative process).
*   Code examples before Docusaurus integration.
*   Validation/testing tasks after implementation.

### Parallel Opportunities

*   All tasks marked [P] can run in parallel (different files, no dependencies).
*   Different user stories (once foundational phase is complete) can be worked on in parallel by different team members, especially US1, US2. US3 and US4 have some dependency on US1. US6 has significant dependencies.

---

## Implementation Strategy

### MVP First (User Story 1 Only)

1.  Complete Phase 1: Setup
2.  Complete Phase 2: Foundational (CRITICAL - blocks all stories)
3.  Complete Phase 3: User Story 1 (ROS 2 Basics)
4.  **STOP and VALIDATE**: Test User Story 1 independently.
5.  Deploy/demo if ready (e.g., first module content live).

### Incremental Delivery

1.  Complete Setup + Foundational → Foundation ready.
2.  Add User Story 1 → Test independently → Deploy/Demo (MVP!).
3.  Add User Story 2 → Test independently → Deploy/Demo.
4.  Add User Story 3 → Test independently → Deploy/Demo.
5.  Continue for US4, US5.
6.  Add User Story 6 (Capstone) → Test independently → Deploy/Demo.
7.  Each story adds value without breaking previous stories.

---

## Notes

*   [P] tasks = different files, no dependencies.
*   [Story] label maps task to specific user story for traceability.
*   Each user story should be independently completable and testable.
*   Verify content and examples are consistent with `spec.md` and `plan.md`.
*   Commit after each task or logical group.
*   Stop at any checkpoint to validate story independently.
*   Avoid: vague tasks, same file conflicts, cross-story dependencies that break independence.