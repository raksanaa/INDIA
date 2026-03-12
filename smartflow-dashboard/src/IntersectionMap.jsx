import React from 'react';
import './IntersectionMap.css';

const IntersectionMap = ({ laneData, isAmbulanceMode }) => {
    // laneData = { lane1: { count, greenTime, isGreen }, ... }

    const renderVehicles = (count, lanePos) => {
        // Generate simple vehicle dots based on count (max 10 for visual sanity)
        const visualCount = Math.min(count, 12);
        return Array.from({ length: visualCount }).map((_, i) => (
            <div key={`veh-${lanePos}-${i}`} className={`vehicle vehicle-${lanePos}`} style={{
                '--delay': `${i * 0.2}s`,
                '--offset': `${(i % 3) * 5}px`
            }} />
        ));
    };

    const getLightClass = (isGreen, isRed) => {
        if (isGreen) return 'light green';
        if (isRed) return 'light red';
        return 'light yellow';
    };

    return (
        <div className="intersection-container">
            <div className="road vertical-road">
                <div className="lane south-bound">
                    {renderVehicles(laneData.lane1.count, 'top')}
                </div>
                <div className="lane road-divider"></div>
                <div className="lane north-bound">
                    {renderVehicles(laneData.lane3.count, 'bottom')}
                    {isAmbulanceMode && <div className="vehicle ambulance">🚑</div>}
                </div>
            </div>

            <div className="road horizontal-road">
                <div className="lane west-bound">
                    {renderVehicles(laneData.lane2.count, 'right')}
                </div>
                <div className="lane road-divider-horizontal"></div>
                <div className="lane east-bound">
                    {renderVehicles(laneData.lane4.count, 'left')}
                </div>
            </div>

            <div className="center-box">
                <div className="junction-mark"></div>
            </div>

            {/* Traffic Lights */}
            <div className={`traffic-light tl-top ${getLightClass(isAmbulanceMode ? false : laneData.lane1.isGreen, isAmbulanceMode || !laneData.lane1.isGreen)}`}></div>
            <div className={`traffic-light tl-bottom ${getLightClass(isAmbulanceMode ? true : laneData.lane3.isGreen, !isAmbulanceMode && !laneData.lane3.isGreen)}`}></div>
            <div className={`traffic-light tl-left ${getLightClass(isAmbulanceMode ? false : laneData.lane4.isGreen, isAmbulanceMode || !laneData.lane4.isGreen)}`}></div>
            <div className={`traffic-light tl-right ${getLightClass(isAmbulanceMode ? false : laneData.lane2.isGreen, isAmbulanceMode || !laneData.lane2.isGreen)}`}></div>

        </div>
    );
};

export default IntersectionMap;
