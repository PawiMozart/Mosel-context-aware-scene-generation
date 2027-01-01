import { app } from "../../scripts/app.js";

app.registerExtension({
    name: "mosel.pose_editor",

    async nodeCreated(node) {
        if (node.comfyClass !== "MoselPoseEditor") {
            return;
        }

        // --------------------------------------------------
        // Editor state
        // --------------------------------------------------

        let originalPose = null;
        let workingPose = null;
        let transform = null;
        let draggingLandmark = null;

        const canvasWidth = 640;
        const canvasHeight = 520;
        const landmarkRadius = 6;

        // --------------------------------------------------
        // Build editor interface
        // --------------------------------------------------

        const root = document.createElement("div");

        root.style.cssText = `
            display: flex;
            flex-direction: column;
            gap: 8px;
            width: 100%;
            padding: 6px;
            box-sizing: border-box;
        `;

        const status = document.createElement("div");

        status.textContent = "Waiting for a pose...";
        status.style.cssText = `
            color: #aaa;
            font-size: 12px;
        `;

        const canvas = document.createElement("canvas");

        canvas.width = canvasWidth;
        canvas.height = canvasHeight;

        canvas.style.cssText = `
            width: 100%;
            height: auto;
            background: #202020;
            border: 1px solid #555;
            border-radius: 4px;
            touch-action: none;
            cursor: crosshair;
        `;

        const controls = document.createElement("div");

        controls.style.cssText = `
            display: flex;
            gap: 8px;
        `;

        function createButton(label) {
            const button = document.createElement("button");

            button.textContent = label;
            button.type = "button";

            button.style.cssText = `
                flex: 1;
                padding: 7px;
                cursor: pointer;
            `;

            return button;
        }

        const resetButton = createButton("Reset");
        const downloadButton = createButton("Download JSON");

        controls.appendChild(resetButton);
        controls.appendChild(downloadButton);

        root.appendChild(status);
        root.appendChild(canvas);
        root.appendChild(controls);

        node.addDOMWidget(
            "pose_editor",
            "custom",
            root,
            {
                serialize: false,
            }
        );

        // Prevent editor interactions from dragging the ComfyUI node.
        root.addEventListener("pointerdown", event => {
            event.stopPropagation();
        });

        // --------------------------------------------------
        // Helpers
        // --------------------------------------------------

        function cloneData(data) {
            return JSON.parse(JSON.stringify(data));
        }

        function getLandmarkMap() {
            const result = new Map();

            if (!workingPose) {
                return result;
            }

            for (const landmark of workingPose.pose.landmarks) {
                result.set(landmark.landmark, landmark);
            }

            return result;
        }

        function isPositionKnown(landmark) {
            return (
                landmark &&
                landmark.position_state === "KNOWN" &&
                landmark.position &&
                Number.isFinite(landmark.position.x) &&
                Number.isFinite(landmark.position.y)
            );
        }

        // --------------------------------------------------
        // Coordinate projection
        // --------------------------------------------------

        function createTransform() {
            const landmarks = getLandmarkMap();

            const positions = [];

            for (const landmark of landmarks.values()) {
                if (isPositionKnown(landmark)) {
                    positions.push(landmark.position);
                }
            }

            if (positions.length === 0) {
                return null;
            }

            const xs = positions.map(position => position.x);
            const ys = positions.map(position => position.y);

            const margin = 0.25;

            const minX = Math.min(...xs) - margin;
            const maxX = Math.max(...xs) + margin;
            const minY = Math.min(...ys) - margin;
            const maxY = Math.max(...ys) + margin;

            const rangeX = Math.max(maxX - minX, 0.1);
            const rangeY = Math.max(maxY - minY, 0.1);

            const padding = 65;

            const scale = Math.min(
                (canvasWidth - padding * 2) / rangeX,
                (canvasHeight - padding * 2) / rangeY
            );

            return {
                scale,
                centreX: (minX + maxX) / 2,
                centreY: (minY + maxY) / 2,
            };
        }

        function project(position) {
            return {
                x:
                    canvasWidth / 2 +
                    (position.x - transform.centreX) * transform.scale,

                y:
                    canvasHeight / 2 -
                    (position.y - transform.centreY) * transform.scale,
            };
        }

        function unproject(x, y) {
            return {
                x:
                    (x - canvasWidth / 2) / transform.scale +
                    transform.centreX,

                y:
                    transform.centreY -
                    (y - canvasHeight / 2) / transform.scale,
            };
        }

        // --------------------------------------------------
        // Rendering
        // --------------------------------------------------

        function render() {
            const context = canvas.getContext("2d");

            context.clearRect(0, 0, canvasWidth, canvasHeight);

            context.fillStyle = "#202020";
            context.fillRect(0, 0, canvasWidth, canvasHeight);

            if (!workingPose) {
                context.fillStyle = "#aaaaaa";
                context.font = "16px sans-serif";
                context.fillText(
                    "Load a pose to begin editing.",
                    20,
                    35
                );

                return;
            }

            const landmarks = getLandmarkMap();

            // Draw skeleton connections.
            for (const [startName, endName] of workingPose.connections) {
                const startLandmark = landmarks.get(startName);
                const endLandmark = landmarks.get(endName);

                if (
                    !isPositionKnown(startLandmark) ||
                    !isPositionKnown(endLandmark)
                ) {
                    continue;
                }

                const start = project(startLandmark.position);
                const end = project(endLandmark.position);

                const hidden =
                    startLandmark.visibility_state === "HIDDEN" ||
                    endLandmark.visibility_state === "HIDDEN";

                context.beginPath();
                context.moveTo(start.x, start.y);
                context.lineTo(end.x, end.y);

                context.strokeStyle = hidden ? "#888888" : "#dddddd";
                context.lineWidth = 3;
                context.setLineDash(hidden ? [7, 5] : []);

                context.stroke();
            }

            context.setLineDash([]);

            // Draw landmark points and labels.
            for (const [name, landmark] of landmarks) {
                if (!isPositionKnown(landmark)) {
                    continue;
                }

                const point = project(landmark.position);

                const hidden =
                    landmark.visibility_state === "HIDDEN";

                context.beginPath();

                context.arc(
                    point.x,
                    point.y,
                    landmarkRadius,
                    0,
                    Math.PI * 2
                );

                context.fillStyle = hidden ? "#202020" : "#ffffff";
                context.strokeStyle = hidden ? "#aaaaaa" : "#ffffff";
                context.lineWidth = 2;

                context.fill();
                context.stroke();

                context.fillStyle = hidden ? "#aaaaaa" : "#ffffff";
                context.font = "12px sans-serif";

                context.fillText(
                    name,
                    point.x + 10,
                    point.y - 8
                );
            }

            // Header.
            context.fillStyle = "#ffffff";
            context.font = "14px sans-serif";

            context.fillText(
                workingPose.pose.metadata.name,
                12,
                20
            );
        }

        // --------------------------------------------------
        // Landmark dragging
        // --------------------------------------------------

        function canvasPosition(event) {
            const rect = canvas.getBoundingClientRect();

            return {
                x: (event.clientX - rect.left) *
                    (canvas.width / rect.width),

                y: (event.clientY - rect.top) *
                    (canvas.height / rect.height),
            };
        }

        canvas.addEventListener("pointerdown", event => {
            if (!workingPose || !transform) {
                return;
            }

            event.preventDefault();
            event.stopPropagation();

            const mouse = canvasPosition(event);
            const landmarks = getLandmarkMap();

            let closestName = null;
            let closestDistance = 18;

            for (const [name, landmark] of landmarks) {
                if (!isPositionKnown(landmark)) {
                    continue;
                }

                const point = project(landmark.position);

                const dx = mouse.x - point.x;
                const dy = mouse.y - point.y;

                const distance = Math.sqrt(dx * dx + dy * dy);

                if (distance < closestDistance) {
                    closestDistance = distance;
                    closestName = name;
                }
            }

            if (closestName !== null) {
                draggingLandmark = closestName;
                canvas.setPointerCapture(event.pointerId);
                canvas.style.cursor = "grabbing";
            }
        });

        canvas.addEventListener("pointermove", event => {
            if (!draggingLandmark || !workingPose || !transform) {
                return;
            }

            event.preventDefault();
            event.stopPropagation();

            const mouse = canvasPosition(event);
            const position = unproject(mouse.x, mouse.y);

            const landmark = getLandmarkMap().get(draggingLandmark);

            landmark.position.x = position.x;
            landmark.position.y = position.y;

            render();
        });

        function stopDragging(event) {
            if (draggingLandmark === null) {
                return;
            }

            draggingLandmark = null;
            canvas.style.cursor = "crosshair";

            if (event && canvas.hasPointerCapture(event.pointerId)) {
                canvas.releasePointerCapture(event.pointerId);
            }

            status.textContent = "Pose modified. Ready to export.";
        }

        canvas.addEventListener("pointerup", stopDragging);
        canvas.addEventListener("pointercancel", stopDragging);

        // --------------------------------------------------
        // Reset
        // --------------------------------------------------

        resetButton.addEventListener("click", event => {
            event.stopPropagation();

            if (!originalPose) {
                return;
            }

            workingPose = cloneData(originalPose);
            transform = createTransform();

            status.textContent = "Original pose restored.";

            render();
        });

        // --------------------------------------------------
        // JSON export
        // --------------------------------------------------

        downloadButton.addEventListener("click", event => {
            event.stopPropagation();

            if (!workingPose) {
                return;
            }

            const output = cloneData(workingPose.pose);

            const json = JSON.stringify(output, null, 4);

            const blob = new Blob(
                [json],
                { type: "application/json" }
            );

            const url = URL.createObjectURL(blob);

            const link = document.createElement("a");

            const name = output.metadata.name
                .replace(/[^a-z0-9_-]/gi, "_")
                .toLowerCase();

            link.href = url;
            link.download = `${name}_edited.json`;

            document.body.appendChild(link);
            link.click();
            link.remove();

            URL.revokeObjectURL(url);

            status.textContent = "Edited JSON exported.";
        });

        // --------------------------------------------------
        // Receive pose from Python node
        // --------------------------------------------------

        const previousOnExecuted = node.onExecuted;

        node.onExecuted = function(message) {
            previousOnExecuted?.apply(this, arguments);

            if (!message || !message.pose_data) {
                return;
            }

            try {
                const data = JSON.parse(message.pose_data[0]);

                originalPose = cloneData(data);
                workingPose = cloneData(data);

                transform = createTransform();

                status.textContent =
                    `Loaded: ${workingPose.pose.metadata.name}`;

                render();
            } catch (error) {
                console.error(
                    "[Mosel] Failed to load pose into editor:",
                    error
                );

                status.textContent = "Failed to load pose.";
            }
        };

        render();
    },
});