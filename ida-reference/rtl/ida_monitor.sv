// Illustrative control skeleton. Inputs must originate from trusted hardware.
module ida_monitor (
    input logic clk, rst_n, start, irq_enter, irq_exit,
    input logic protected_write, execution_fault, measurement_complete, finish,
    output logic auth_enable
);
    typedef enum logic [1:0] {IDLE, MEASURE, PAUSED, INVALID} state_t;
    state_t state;
    // Authentication module must consume this pulse and bind the trusted digest.
    always_comb begin
        auth_enable = (state == MEASURE) && finish && measurement_complete
                      && !protected_write && !execution_fault && !irq_enter
                      && !irq_exit && !start && rst_n;
    end
    always_ff @(posedge clk or negedge rst_n) begin
        if (!rst_n) state <= IDLE;
        else case (state)
            IDLE: if (start && !protected_write && !execution_fault && !irq_enter && !irq_exit && !finish) state <= MEASURE;
            MEASURE: if (protected_write || execution_fault || start || irq_exit) state <= INVALID;
                     else if (finish) state <= IDLE;
                     else if (irq_enter) state <= PAUSED;
            PAUSED: if (protected_write || execution_fault || start || irq_enter || finish) state <= INVALID;
                    else if (irq_exit) state <= MEASURE;
            INVALID: if (finish) state <= IDLE;
            default: state <= INVALID;
        endcase
    end
endmodule
