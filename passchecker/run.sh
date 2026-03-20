#!/bin/bash

while true
do

        echo "====================="

        echo "Password Tool"

        echo "====================="

        echo "1. Check Password"

        echo "2. Enhance Password"

        echo "3. Exit"

        read -p "Choose an option: " choice

        # OPTION 1
        if [[ "$choice" == "1" ]]; then
                read -p "Enter password: " pass
                python3 checkercp.py check "$pass"

        # OPTION 2
        elif [[ "$choice" == "2" ]]; then
                read -p "Enter password: " pass

                while true
                do
                        python3 checkercp.py enhance "$pass"
                        read -p "Another Suggestion? (y/n): " again

                        if [[ "$again" != "y" ]]; then
                                break
                        fi
                done


        # EXIT
        elif [[ "$choice" == "3" ]]; then
                echo "GoodBye!"
                break

        else
                echo "Invalid option"
        fi

        echo ""

done